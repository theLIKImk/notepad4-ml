"""
Single-file multi-language build of Notepad4-ML with zig c++ (zig >= 0.15).

All 11 translations are linked INTO Notepad4-ML.exe, so the release zip has no
``locale/`` directory.  Used by .github/workflows/release.yml and by local builds.

    python build/zig/build.py --target x86_64   --out build/zig/x64
    python build/zig/build.py --target x86      --out build/zig/x86
    python build/zig/build.py --target aarch64  --out build/zig/arm64
    python build/zig/build.py --target thumb    --out build/zig/arm32

``--out`` is relative to the repository root.  ``--zig`` selects the zig executable
(default: ``zig`` on PATH).  ``--skip-matepath`` builds the editor only.
"""
import argparse
import concurrent.futures
import os
import shutil
import subprocess
import sys
import time

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
LANGS = ("de", "fr", "it", "ja", "ko", "pl", "pt-BR", "ru", "sl", "zh-Hans", "zh-Hant")
LIBS = ["-lkernel32", "-luser32", "-lgdi32", "-lcomctl32", "-lcomdlg32", "-ladvapi32",
        "-lshlwapi", "-lshell32", "-lole32", "-loleaut32", "-luuid", "-luxtheme",
        "-lmsimg32", "-lversion", "-limm32"]
LINK = ["-municode", "-static", "-O2", "-fno-rtti", "-Wl,--subsystem,windows", "-Wl,--gc-sections"]
CXXFLAGS = ["-std=gnu++20", "-municode", "-O2", "-ffast-math", "-fno-rtti", "-fomit-frame-pointer",
            "-Wno-error=date-time", "-Wno-macro-redefined"]

# zig triple -> (PE machine, preprocessor defines, VERSION_FILEVERSION_ARCH suffix)
TARGETS = {
    "x86_64": ("x86_64-windows-gnu", ["-D_WIN64"], "64-bit"),
    "x86": ("x86-windows-gnu", ["-D_WIN32"], "32-bit"),
    "aarch64": ("aarch64-windows-gnu", ["-D_WIN64", "-D_ARM64_", "-D_M_ARM64", "-D__aarch64__"], "arm64"),
    "thumb": ("thumb-windows-gnu", ["-D_WIN32", "-D_ARM_", "-D_M_ARM", "-D__arm__"], "arm32"),
}


def run(cmd, tail=6000):
    p = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    return p.returncode, (p.stderr or "")[-tail:]


def rc(zig, out, srcdir, rcfile, defs, extra=()):
    cmd = [zig, "rc", "/fo", out, "/i", srcdir, "/c", "65001",
           "/d", "RC_INVOKED", "/d", "UNICODE", "/d", "_UNICODE", "/y"]
    for d in defs:
        cmd += ["/d", d]
    cmd += list(extra)
    cmd.append(rcfile)
    return run(cmd, 2000)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True, choices=sorted(TARGETS))
    ap.add_argument("--out", required=True, help="output directory, relative to the repo root")
    ap.add_argument("--zig", default="zig")
    ap.add_argument("--jobs", type=int, default=min(10, (os.cpu_count() or 4) * 2))
    ap.add_argument("--skip-matepath", action="store_true")
    args = ap.parse_args()

    triple, arch_defs, arch_name = TARGETS[args.target]
    out = os.path.normpath(os.path.join(ROOT, args.out))
    if not out.startswith(ROOT):
        sys.exit("--out must be inside the repository")
    zig = args.zig
    obj = os.path.join(out, "obj")
    os.makedirs(obj, exist_ok=True)
    target = ["-target", triple]
    cppflags = ["-D_WINDOWS", "-DNOMINMAX", "-DWIN32_LEAN_AND_MEAN", "-DSTRICT_TYPED_ITEMIDS",
                "-DUNICODE", "-D_UNICODE", "-DBOOST_REGEX_STANDALONE", "-DNO_CXX11_REGEX",
                "-DNDEBUG", "-D_WIN32_WINNT=0x0601", "-DWINVER=0x0601"] + arch_defs

    groups = {
        "scintilla": [os.path.join(ROOT, "scintilla", d) for d in ("lexers", "lexlib", "src", "win32")],
        "notepad4": [os.path.join(ROOT, "src"), os.path.join(ROOT, "src", "EditLexers")],
    }
    inc = {
        "scintilla": [os.path.join(ROOT, "scintilla", "include"), os.path.join(ROOT, "scintilla", "lexlib"), os.path.join(ROOT, "scintilla", "src")],
        "notepad4": [os.path.join(ROOT, "src"), os.path.join(ROOT, "src", "EditLexers"), os.path.join(ROOT, "scintilla", "include")],
    }

    def sources(dirs, exts):
        res = []
        for d in dirs:
            for f in sorted(os.listdir(d)):
                if f.endswith(exts):
                    res.append(os.path.join(d, f))
        return res

    def obj_for(group, src):
        return os.path.join(obj, group, os.path.splitext(os.path.basename(src))[0] + "_" + os.path.basename(os.path.dirname(src)) + ".o")

    def build_one(group, src, flags, includes):
        dst = obj_for(group, src)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(src):
            return (src, dst, 0, "")
        cmd = [zig, "c++"] + target + CXXFLAGS + flags + ["-I" + p for p in includes] + ["-c", src, "-o", dst]
        code, err = run(cmd, 4000)
        return (src, dst, code, err)

    jobs = [(g, s) for g, dirs in groups.items() for s in sources(dirs, (".cxx", ".cpp"))]
    print("target %s (%s): %d sources" % (triple, arch_name, len(jobs)), flush=True)
    t0 = time.time()
    failed = []
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as ex:
        futs = [ex.submit(build_one, g, s, cppflags, inc[g]) for g, s in jobs]
        for f in concurrent.futures.as_completed(futs):
            src, dst, code, err = f.result()
            done += 1
            if code != 0:
                failed.append((src, err))
                print("FAIL", os.path.basename(src), flush=True)
            elif done % 50 == 0:
                print("  compiled %d/%d  %.1fs" % (done, len(jobs), time.time() - t0), flush=True)
    print("compiled in %.1fs, failures=%d" % (time.time() - t0, len(failed)), flush=True)
    for src, err in failed[:12]:
        print("=== ", src, "\n", err, flush=True)
    if failed:
        sys.exit(1)

    lib = os.path.join(out, "libscintilla.a")
    if os.path.exists(lib):
        os.remove(lib)
    code, err = run([zig, "ar", "crs", lib] + [obj_for("scintilla", s) for s in sources(groups["scintilla"], (".cxx",))], 500)
    print("ar rc", code, err, flush=True)
    if code:
        sys.exit(1)

    code, err = rc(zig, os.path.join(out, "Notepad4-ML.res"), os.path.join(ROOT, "src"),
                   os.path.join(ROOT, "src", "Notepad4.rc"), arch_defs)
    print("rc", code, err, flush=True)
    if code:
        sys.exit(1)

    # Language resources.  They are build intermediates that get linked into the exe.
    # .res files are architecture independent, so they are shared by all targets.
    lang_dir = os.path.join(ROOT, "build", "zig", "locale")
    os.makedirs(lang_dir, exist_ok=True)
    lang_res = []
    for lang in LANGS:
        res = os.path.join(lang_dir, "Notepad4(%s).res" % lang)
        src = os.path.join(ROOT, "locale", lang, "Notepad4.rc")
        if not os.path.isfile(res) or os.path.getmtime(res) < os.path.getmtime(src):
            code, err = rc(zig, res, os.path.join(ROOT, "src"), src, [],
                           extra=["/d", "NP2_EMBEDDED_NO_MANIFEST"])
            if code:
                # never link an English-only exe by accident
                print("ABORT: cannot build language resource", lang, "\n", err, flush=True)
                sys.exit(1)
            print("locale", lang, "ok", flush=True)
        lang_res.append(res)
    print("locale: %d languages linked into the exe" % len(lang_res), flush=True)

    np_objs = [obj_for("notepad4", s) for s in sources(groups["notepad4"], (".cpp"))]
    exe = os.path.join(out, "Notepad4-ML.exe")
    rsp = os.path.join(out, "link.rsp")
    with open(rsp, "w", encoding="utf-8") as f:
        f.write("\n".join(np_objs + [lib, os.path.join(out, "Notepad4-ML.res")] + lang_res))
    code, err = run([zig, "c++"] + target + LINK + ["@" + rsp] + LIBS + ["-o", exe])
    print("link", code, err, flush=True)
    if code:
        sys.exit(1)
    print("OK", exe, os.path.getsize(exe), flush=True)

    for src, dst in ((os.path.join(ROOT, "doc", "Notepad4-ML.ini"), os.path.join(out, "Notepad4-ML.ini-default")),
                     (os.path.join(ROOT, "doc", "Notepad4 DarkTheme.ini"), os.path.join(out, "Notepad4-ML DarkTheme.ini-default"))):
        if os.path.isfile(src):
            shutil.copyfile(src, dst)
            print("template", os.path.basename(dst), flush=True)

    if args.skip_matepath:
        return

    # ---- matepath.exe ----
    mdir = os.path.join(ROOT, "matepath", "src")
    mobj = os.path.join(out, "obj_matepath")
    os.makedirs(mobj, exist_ok=True)
    msrcs = [os.path.join(mdir, f) for f in sorted(os.listdir(mdir)) if f.endswith(".cpp")]
    mobjs = []
    mfail = 0
    for src in msrcs:
        o = os.path.join(mobj, os.path.splitext(os.path.basename(src))[0] + ".o")
        mobjs.append(o)
        if os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(src):
            continue
        code, err = run([zig, "c++"] + target + CXXFLAGS + cppflags + ["-I" + mdir, "-c", src, "-o", o], 1500)
        if code:
            mfail += 1
            print("MATEPATH FAIL", os.path.basename(src), "\n", err, flush=True)
    if mfail:
        sys.exit(1)
    print("matepath compiled %d sources" % len(msrcs), flush=True)
    mres = os.path.join(out, "matepath.res")
    code, err = rc(zig, mres, mdir, os.path.join(mdir, "matepath.rc"), arch_defs)
    print("matepath rc", code, err, flush=True)
    if code:
        sys.exit(1)
    mexe = os.path.join(out, "matepath.exe")
    mrsp = os.path.join(out, "link_matepath.rsp")
    with open(mrsp, "w", encoding="utf-8") as f:
        f.write("\n".join(mobjs + [mres]))
    code, err = run([zig, "c++"] + target + LINK + ["@" + mrsp] + LIBS + ["-o", mexe])
    print("matepath link", code, err, flush=True)
    if code:
        sys.exit(1)
    print("MATEPATH OK", mexe, os.path.getsize(mexe), flush=True)

    # ---- package ----
    import zipfile
    rel = os.path.join(ROOT, "build", "zig", "dist")
    os.makedirs(rel, exist_ok=True)
    arch = {"x86_64": "win64", "x86": "win32", "aarch64": "arm64", "thumb": "arm32"}[args.target]
    # same three numbers as VERSION_FILEVERSION in src/Version.h: MINOR.BUILD_NUM.REV
    nums = {}
    with open(os.path.join(ROOT, "src", "VersionRev.h"), encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) == 3 and parts[0] == "#define":
                nums[parts[1]] = parts[2]
    version = ".".join(nums[k] for k in ("VERSION_MINOR", "VERSION_BUILD_NUM", "VERSION_REV"))
    stage = os.path.join(rel, "Notepad4-ML-%s-%s" % (version, arch))
    if os.path.exists(stage):
        shutil.rmtree(stage)
    os.makedirs(stage)
    files = [
        (exe, "Notepad4-ML.exe"),
        (os.path.join(ROOT, "doc", "Notepad4-ML.ini"), "Notepad4-ML.ini-default"),
        (os.path.join(ROOT, "doc", "Notepad4-ML DarkTheme.ini"), "Notepad4-ML DarkTheme.ini-default"),
        (os.path.join(ROOT, "LICENSE"), "LICENSE"),
        (os.path.join(ROOT, "License.txt"), "License.txt"),
        (os.path.join(ROOT, "NOTICE"), "NOTICE"),
        (os.path.join(ROOT, "readme.md"), "README.md"),
        (os.path.join(ROOT, "readme_zh_cn.md"), "readme_zh_cn.md"),
        (os.path.join(ROOT, "docs", "Notepad4-ml-bar.png"), "docs/Notepad4-ml-bar.png"),
    ]
    if os.path.isfile(mexe):
        files.insert(1, (mexe, "matepath.exe"))
    for src, name in files:
        if not os.path.isfile(src):
            # matepath is optional on targets where it does not build
            continue
        dst = os.path.join(stage, name)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
    if not os.path.isfile(mexe):
        print("WARNING: package without matepath.exe", flush=True)
    # no locale/ directory: all 11 languages are linked into Notepad4-ML.exe    import zipfile
    zippath = os.path.join(rel, "Notepad4-ML-%s-%s.zip" % (version, arch))
    if os.path.exists(zippath):
        os.remove(zippath)
    base = os.path.basename(stage)
    with zipfile.ZipFile(zippath, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, names in os.walk(stage):
            for n in sorted(names):
                full = os.path.join(root, n)
                z.write(full, base + "/" + os.path.relpath(full, stage).replace(os.sep, "/"))
    with zipfile.ZipFile(zippath) as z:
        bad = z.testzip()
    assert bad is None, bad
    print("ZIP", zippath, os.path.getsize(zippath), flush=True)
    for info in zipfile.ZipFile(zippath).infolist():
        print("   ", info.filename, info.file_size, flush=True)


if __name__ == "__main__":
    main()
