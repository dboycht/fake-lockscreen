# Fake Lockscreen

A lightweight Windows fake lockscreen utility. Instantly turns your screen black — optionally turning off the monitor backlight — and exits with a single press of the **Enter** key.

English | [简体中文](#简体中文)

---

## Features

- **Zero or minimal dependencies**: Uses only Python standard library by default.
- **Two modes**:
  - **Black-screen mode**: Full-screen black overlay, monitor backlight stays on. Instant exit.
  - **Backlight-off mode**: Full-screen black overlay + turns off the monitor backlight. Looks like real screen sleep.
- **Lightweight**: Tkinter-only mode runs a single thread with near-zero CPU usage.
- **Exit with Enter** (main keyboard or numpad) or a mouse click.
- **Optional global hotkey**: `pynput` can be enabled so Enter works even if the window loses focus.
- **Logging**: Writes detailed logs to `fake_lockscreen.log` for easy troubleshooting.

---

## Requirements

- Windows
- Python 3.7+
- `pynput` is **optional** (only needed for global keyboard listening in backlight-off mode)

---

## Quick Start

### Black-screen mode (recommended for speed)

Double-click:

```text
start_lockscreen.bat
```

Or run directly:

```bash
python fake_lockscreen.py
```

### Backlight-off mode (looks like real screen sleep)

Double-click:

```text
start_lockscreen_backlight.bat
```

Or run directly:

```bash
python fake_lockscreen_backlight.py
```

Press **Enter** to exit.

---

## Files

| File | Description |
|------|-------------|
| `fake_lockscreen.py` | Black-screen mode. No third-party dependencies. |
| `fake_lockscreen_backlight.py` | Backlight-off mode. Optional `pynput` dependency. |
| `start_lockscreen.bat` | Double-click launcher for black-screen mode. |
| `start_lockscreen_backlight.bat` | Double-click launcher for backlight-off mode. Auto-installs `pynput` if missing. |
| `fake_lockscreen.log` | Runtime log file (auto-generated, ignored by git). |

---

## Environment Variables

Set these before running the script to change behavior:

| Variable | Values | Effect |
|----------|--------|--------|
| `NO_PYNPUT` | `1` | Disable `pynput` and use Tkinter-only mode (lowest resource usage). |
| `NO_PYNPUT` | `0` or unset | Use `pynput` if installed. |

Example:

```bash
set NO_PYNPUT=1
python fake_lockscreen_backlight.py
```

---

## Why does backlight-off mode feel slightly slower?

When the monitor backlight is really turned off, waking it up again takes a few hundred milliseconds — this is hardware delay, not code delay. The code already destroys the black window **before** sending the wake command, so the desktop appears as fast as possible.

If you want instant exit, use **black-screen mode**.

---

## Troubleshooting

Check `fake_lockscreen.log` for details.

| Symptom | Solution |
|---------|----------|
| Program crashes or does not exit on Enter | Run as administrator. `pynput` global hooks need admin rights on some systems. |
| Backlight-off mode does not turn off backlight | Run as administrator. |
| Want lowest resource usage | Set `NO_PYNPUT=1` and use black-screen mode. |

---

## License

[MIT](LICENSE)

---

## 简体中文

一个轻量的 Windows 伪锁屏工具。一键让屏幕全黑，可选关闭显示器背光，按 **回车键** 即可退出。

### 两种模式

- **纯黑屏模式**：只显示全屏黑色，显示器背光仍然亮着。按回车瞬间退出。
- **关背光模式**：全屏黑屏 + 真正关闭显示器背光，看起来像真的息屏。

### 快速开始

双击即可运行：

- 纯黑屏：`start_lockscreen.bat`
- 关背光：`start_lockscreen_backlight.bat`

按 **回车键** 退出。

### 最低资源占用

设置环境变量 `NO_PYNPUT=1` 并运行纯黑屏模式，此时只使用 Tkinter，无第三方依赖，仅一个主线程运行。
