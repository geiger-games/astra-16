@echo off
python main.py
if %errorlevel% neq 0 (
    echo Python 3 is required to run this program.
    pause
)