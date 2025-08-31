@echo off
REM Print Folder Structure - Windows Batch Launcher
REM Usage: pfs.bat [path] [options]

setlocal

REM Get the directory where this batch file is located
set "SCRIPT_DIR=%~dp0"

REM Check if virtual environment exists
if not exist "%SCRIPT_DIR%.venv\Scripts\python.exe" (
    echo Error: Virtual environment not found at %SCRIPT_DIR%.venv
    echo Please run: uv venv ^&^& uv pip install -e .
    pause
    exit /b 1
)

REM Use the virtual environment Python to run the tool
"%SCRIPT_DIR%.venv\Scripts\python.exe" -m print_folder_structure %*

REM Pause only if there was an error (exit code != 0)
if errorlevel 1 (
    echo.
    echo Press any key to continue...
    pause >nul
)