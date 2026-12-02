# Notepad4-ML 0.2.2

English | [中文](#中文说明)

Based on upstream Notepad4 v26.10 (r6392, 7b269f54). Changes since 0.2.1:

- **Fix: wrong syntax highlighting after switching back to a tab** — the editor could keep showing the other file's highlighting
- **"Always Open in New Window" now splits all tabs into windows** and hides the tab bar; untick it to show the tab bar again
- **Double-click a tab to close it**; scroll the mouse wheel over the tab bar to switch tabs
- Scrollbar marks are centered on the scrollbar, drawn above the thumb, no longer vanish while dragging, and are positioned correctly with word wrap; fixed flicker and scrolling lag
- **New caret position mark** (a thinner mark above the match marks). Its color is set in "Scrollbar Marks" settings; colors are shown as `#RRGGBB`

| File | Description |
| --- | --- |
| `Notepad4-ML-0.2.2-win64.zip` | 64-bit, Windows 7 SP1+ |
| `Notepad4-ML-0.2.2-win32.zip` | 32-bit, Windows 7 SP1+ |
| `Notepad4-ML-0.2.2-arm64.zip` | ARM64, Windows 10 on ARM |
| `Notepad4-ML-0.2.2-arm32.zip` | ARM32, Windows 10 on ARM |

Portable, unpack and run. Single file: all 11 languages are built into `Notepad4-ML.exe`. Built by GitHub Actions.

> [!IMPORTANT]
> **AI-assisted development**: the changes in this fork were generated with AI involvement; review before production use and back up important files.
> **Check upstream first**: if the problem also reproduces in official Notepad4, report it to [zufuliu/notepad4](https://github.com/zufuliu/notepad4). Only fork-specific issues (tabs, scrollbar marks, new-window behavior, edit-state memory) belong here.

<details>
<summary><a id="中文说明"></a><b>中文说明</b></summary>

基于上游 Notepad4 v26.10 (r6392, 7b269f54)。0.2.1 以来的改动：

- **修复：切回标签后语法高亮错误** —— 切换到另一个文件再切回时，可能仍显示另一个文件的高亮
- **勾选“只从新窗口打开”后把全部标签拆成独立窗口**，并隐藏标签栏；取消勾选即重新显示标签栏
- **双击标签关闭**；在标签栏上滚动滚轮切换标签
- 滚动条标记画在滚动条中央、显示在滑块之上，拖动时不再消失，自动换行下位置正确；修复闪烁和滚动卡顿
- **新增光标位置标记**（较细，画在匹配标记之上）。颜色在“滚动条标记”设置中配置，颜色以 `#RRGGBB` 显示

| 文件 | 说明 |
| --- | --- |
| `Notepad4-ML-0.2.2-win64.zip` | 64 位，Windows 7 SP1+ |
| `Notepad4-ML-0.2.2-win32.zip` | 32 位，Windows 7 SP1+ |
| `Notepad4-ML-0.2.2-arm64.zip` | ARM64，Windows 10 on ARM |
| `Notepad4-ML-0.2.2-arm32.zip` | ARM32，Windows 10 on ARM |

免安装，解压即用。单文件：11 种语言全部内置于 `Notepad4-ML.exe`。由 GitHub Actions 构建。

> [!IMPORTANT]
> **AI 辅助开发**：本分支的改动由 AI 参与生成，请在生产环境使用前自行评估，重要文件请先备份。
> **反馈前请先区分上游**：上游官方 Notepad4 也能复现的问题请到 [zufuliu/notepad4](https://github.com/zufuliu/notepad4) 反馈；仅本分支特有的问题（标签、滚动条标记、新窗口、编辑状态记忆）才在此反馈。

</details>
