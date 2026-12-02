## Notepad4-ML 0.2.2

A **fork** of [Notepad4](https://github.com/zufuliu/notepad4) — not an official release, not maintained by the upstream author.

- **Based on upstream**: Notepad4 v26.10 (r6392, 7b269f54)
- **Upstream baseline commit**: 3afea94b18c469b95b504553a5ece1a9e4c57d9e
- **License**: BSD 3-Clause (see LICENSE and NOTICE)
- **Docs**: [English](https://github.com/theLIKImk/Notepad4-ML/blob/main/readme.md) | [简体中文](https://github.com/theLIKImk/Notepad4-ML/blob/main/readme_zh_cn.md)

### New in 0.2.2

**1. Fixed: wrong syntax highlighting after switching back to a tab**
- Switching to another file and back could leave the editor showing the other file's highlighting
- The lexer, auto-completion cache and status bar are now restored for the tab that becomes active

**2. "Always Open in New Window" now splits tabs into windows**
- Enabling it moves every tab into its own window and hides the tab bar
- Disabling it shows the tab bar again (the windows are not merged back)
- Unsaved tabs travel with the new window

**3. Tab bar: double-click and mouse wheel**
- Double-click a tab to close it
- Scroll the mouse wheel over the tab bar to switch tabs (does nothing with `Ctrl` held, reserved for the upstream shortcut)

**4. Scrollbar match marks reworked**
- Marks are drawn centered on the vertical scrollbar and stay on top of the thumb instead of being covered by it
- Marks no longer disappear while dragging the scrollbar
- Marks keep up with the caret and with scrolling done from the keyboard
- **New: caret position mark** (a thinner mark showing where the caret is), drawn above the match marks; color configurable, black by default
- Marks are positioned correctly when word wrap is on
- Fixed flicker and the noticeable lag while scrolling

**5. "Scrollbar Marks" settings dialog**
- Added the caret mark color and its **Default** button
- Colors are shown as `#RRGGBB` values; the dialog text is translated in all 11 languages
- Removed the hint text and increased the bottom margin

### Carried from 0.2.1 and earlier

Remember Edit State, files open as tabs by default, multi-tab editing (drag to reorder, drag between windows), Always Open in New Window, Open in New Window (move semantics), 11 UI languages, single-file multi-language build.

### Download

| File | Description |
| --- | --- |
| `Notepad4-ML-0.2.2-win64.zip` | 64-bit, Windows 7 SP1+ |
| `Notepad4-ML-0.2.2-win32.zip` | 32-bit, Windows 7 SP1+ |
| `Notepad4-ML-0.2.2-arm64.zip` | ARM64, Windows 10 on ARM |
| `Notepad4-ML-0.2.2-arm32.zip` | ARM32, Windows 10 on ARM |

Portable, unpack and run. Each zip contains `Notepad4-ML.exe`, `matepath.exe` (x64/x86), `*.ini-default` templates, LICENSE, NOTICE and README files. All languages are built into the exe — there is no `locale` directory. Built by [GitHub Actions](https://github.com/theLIKImk/Notepad4-ML/actions) from the tagged source.

### Important

- **This project used AI-assisted development.** Code and translations were generated or modified with AI involvement; evaluate before production use and back up important files.
- **Check upstream first.** If a problem reproduces in official Notepad4, report it upstream. Fork-specific issues (tabs, scrollbar marks, new-window behavior, edit-state memory) belong here.

---

<details>
<summary><b>简体中文说明</b></summary>

### Notepad4-ML 0.2.2

本版本是基于上游 [Notepad4](https://github.com/zufuliu/notepad4) 的分支派生版本，不是官方版本，也不由上游作者维护。

- **上游版本**：Notepad4 v26.10 (r6392, 7b269f54)
- **上游基线提交**：3afea94b18c469b95b504553a5ece1a9e4c57d9e
- **许可证**：BSD 3-Clause（见 LICENSE 与 NOTICE）

### 0.2.2 新内容

**1. 修复：切回标签后语法高亮错误**
- 切换到另一个文件再切回时，编辑器可能仍显示另一个文件的高亮
- 现在会为激活的标签恢复词法器、自动补全缓存和状态栏

**2. “只从新窗口打开”现在会把标签拆成独立窗口**
- 勾选后，每个标签移到各自的窗口，并隐藏标签栏
- 取消勾选后重新显示标签栏（窗口不会合并回去）
- 未保存的标签内容随新窗口走

**3. 标签栏：双击与滚轮**
- 双击标签关闭该标签
- 在标签栏上滚动滚轮切换标签（按住 `Ctrl` 时不处理，留给上游快捷键）

**4. 滚动条匹配标记重做**
- 标记画在垂直滚动条中央，并显示在滑块之上，不再被滑块遮住
- 拖动滚动条时标记不再消失
- 光标移动和键盘滚动时标记保持跟随
- **新增光标位置标记**（较细的一条，指示光标所在位置），画在匹配标记之上；颜色可配置，默认黑色
- 开启自动换行时标记位置正确
- 修复闪烁和滚动时的明显卡顿

**5. “滚动条标记”设置对话框**
- 新增光标标记颜色及其**默认**按钮
- 颜色以 `#RRGGBB` 值显示；对话框文字在全部 11 种语言中已翻译
- 移除提示文字，加大底部留白

### 沿自 0.2.1 及更早

记忆编辑状态、打开文件默认追加为标签、多标签编辑（拖拽排序、跨窗口拖动）、只从新窗口打开、在新窗口中打开（移动语义）、11 种界面语言、单文件多语言构建。

### 下载

| 文件 | 说明 |
| --- | --- |
| `Notepad4-ML-0.2.2-win64.zip` | 64 位，Windows 7 SP1+ |
| `Notepad4-ML-0.2.2-win32.zip` | 32 位，Windows 7 SP1+ |
| `Notepad4-ML-0.2.2-arm64.zip` | ARM64，Windows 10 on ARM |
| `Notepad4-ML-0.2.2-arm32.zip` | ARM32，Windows 10 on ARM |

免安装，解压即用。每个 zip 包含 `Notepad4-ML.exe`、`matepath.exe`（x64/x86）、`*.ini-default` 模板、LICENSE、NOTICE 与 README。所有语言内置于 exe，没有 `locale` 目录。由 [GitHub Actions](https://github.com/theLIKImk/Notepad4-ML/actions) 从对应标签的源码构建。

### 重要说明

- **本项目使用了 AI 辅助开发。** 代码与翻译由 AI 参与生成和修改，请在生产环境使用前自行评估，重要文件请先备份。
- **反馈问题前请先区分上游是否同样存在。** 上游也能复现的问题请去上游反馈；仅本分支特有的问题（标签、滚动条标记、新窗口、编辑状态记忆）才在本仓库提交。

</details>
