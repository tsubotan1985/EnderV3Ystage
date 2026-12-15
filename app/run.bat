@echo off
rem Y-Stage Controller 起動用
cd /d "%~dp0.."
if exist ".venv\Scripts\pythonw.exe" (
    ".venv\Scripts\pythonw.exe" "app\main.py"
) else (
    python "app\main.py"
)
