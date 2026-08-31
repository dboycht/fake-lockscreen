@echo off

python --version >nul 2>&1
if errorlevel 1 (
    echo Python not found. Please install Python and add it to PATH.
    pause
    exit /b 1
)

python -c "import pynput" >nul 2>&1
if errorlevel 1 (
    echo Installing pynput...
    python -m pip install pynput
    if errorlevel 1 (
        echo Failed to install pynput. Will run without it ^(Tkinter-only mode^).
    )
)

echo Starting fake lockscreen...
python "%~dp0fake_lockscreen_backlight.py"
if errorlevel 1 (
    echo Program exited with error code %errorlevel%.
    pause
)
