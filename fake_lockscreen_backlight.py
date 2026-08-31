# -*- coding: utf-8 -*-
import os
import sys
import ctypes
import logging
import traceback
import tkinter as tk
from tkinter import messagebox

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(SCRIPT_DIR, "fake_lockscreen.log")

# Reduce console noise; keep detailed file logging.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger("fake_lockscreen")

logger.info("=" * 50)
logger.info("Starting. PID=%s", os.getpid())
logger.info("Script directory: %s", SCRIPT_DIR)

# ---------------------------------------------------------------------------
# Optional pynput import
# ---------------------------------------------------------------------------
keyboard = None
Listener = None
USE_PYNPUT = os.environ.get("NO_PYNPUT", "0") != "1"

if USE_PYNPUT:
    try:
        from pynput import keyboard
        from pynput.keyboard import Listener
        logger.info("pynput loaded (optional)")
    except ImportError as e:
        logger.warning("pynput not available: %s. Falling back to Tkinter-only.", e)
        keyboard = None
        Listener = None
else:
    logger.info("pynput disabled by NO_PYNPUT=1")


# ---------------------------------------------------------------------------
# Monitor power control
# ---------------------------------------------------------------------------
def turn_off_monitor():
    """Turn off the monitor backlight (put display to sleep)."""
    logger.info("Turning monitor OFF")
    ctypes.windll.user32.PostMessageW(0xFFFF, 0x0112, 0xF170, 2)


def turn_on_monitor():
    """Wake the monitor up."""
    logger.info("Turning monitor ON")
    ctypes.windll.user32.PostMessageW(0xFFFF, 0x0112, 0xF170, -1)


# ---------------------------------------------------------------------------
# Unlock / exit logic
# ---------------------------------------------------------------------------
_unlocking = False


def do_unlock(source="unknown", event=None):
    """Run on the Tkinter main thread to safely exit.

    Order: stop listener -> destroy window -> wake monitor asynchronously.
    Destroying the window first gives the fastest visual feedback.
    """
    global _unlocking
    if _unlocking:
        return
    _unlocking = True

    logger.info("Unlock triggered by source=%s", source)

    if listener_obj and listener_obj.is_alive():
        try:
            logger.info("Stopping listener")
            listener_obj.stop()
        except Exception:
            logger.exception("Failed to stop listener")

    try:
        logger.info("Destroying window")
        root.destroy()
        logger.info("Window destroyed")
    except Exception:
        logger.exception("Failed to destroy window")
        sys.exit(1)

    try:
        turn_on_monitor()
    except Exception:
        logger.exception("Failed to turn on monitor")


def on_press(key):
    """pynput callback (listener thread)."""
    if key == keyboard.Key.enter:
        logger.info("pynput captured Enter")
        try:
            root.after(0, lambda: do_unlock(source="pynput-enter"))
        except Exception:
            logger.exception("Error scheduling unlock")


# ---------------------------------------------------------------------------
# UI setup - keep it minimal
# ---------------------------------------------------------------------------
logger.info("Creating window")
root = tk.Tk()
root.title("")
root.configure(background="black")
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)
root.config(cursor="none")
root.protocol("WM_DELETE_WINDOW", lambda: None)
root.bind("<Alt-F4>", lambda e: "break")

# Native Tkinter bindings (zero extra resource cost).
root.bind("<Return>", lambda e: do_unlock(source="tkinter-return"))
root.bind("<KP_Enter>", lambda e: do_unlock(source="tkinter-kp-enter"))
root.bind("<Button-1>", lambda e: do_unlock(source="tkinter-mouse"))

# Optional global listener. Only start if pynput is available.
listener_obj = None
if Listener:
    try:
        listener_obj = Listener(on_press=on_press)
        listener_obj.start()
        logger.info("pynput listener started")
    except Exception as e:
        logger.warning("Could not start pynput listener: %s", e)

# Minimal update, then turn off backlight.
root.update_idletasks()
root.after(200, turn_off_monitor)

# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    try:
        logger.info("Entering mainloop")
        root.mainloop()
        logger.info("Mainloop exited")
    except Exception as e:
        logger.exception("Fatal error")
        try:
            turn_on_monitor()
        except Exception:
            pass
        messagebox.showerror(
            "Fake Lockscreen Error",
            f"Error:\n{str(e)}\n\n{traceback.format_exc()}",
        )
        sys.exit(1)

logger.info("Process finished")
logger.info("=" * 50)
