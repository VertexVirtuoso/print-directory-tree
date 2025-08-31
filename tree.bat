@echo off
REM Print Folder Structure - Enhanced Windows Launcher
REM Usage: tree.bat [path] [options]
REM        tree.bat --help for full options

setlocal enabledelayedexpansion

REM Get the directory where this batch file is located
set "SCRIPT_DIR=%~dp0"

REM Show banner if no arguments
if "%~1"=="" (
    echo.
    echo  Print Folder Structure - Tree Visualizer
    echo  =====================================
    echo.
    echo  Usage: tree.bat ^<path^> [options]
    echo.
    echo  Quick Examples:
    echo    tree.bat .                    # Show current directory
    echo    tree.bat . --ascii           # ASCII mode for compatibility
    echo    tree.bat . -d 3              # Limit to 3 levels deep
    echo    tree.bat . --clipboard       # Copy to clipboard
    echo    tree.bat . --help            # Show all options
    echo.
    echo  Multiple launchers available:
    echo    - pfs.bat    ^(short form^)
    echo    - tree.bat   ^(this file^)
    echo.
    set /p input="Enter path to analyze (or press Enter for current directory): "
    if "!input!"=="" set "input=."
    goto :run_tool
)

REM Check for help flag
if "%~1"=="--help" goto :run_tool
if "%~1"=="-h" goto :run_tool

REM Set the path argument
set "path_arg=%~1"

:run_tool
REM Check if virtual environment exists
if not exist "%SCRIPT_DIR%.venv\Scripts\python.exe" (
    echo.
    echo [ERROR] Virtual environment not found!
    echo.
    echo Please set up the project first:
    echo   1. cd "%SCRIPT_DIR%"
    echo   2. uv venv
    echo   3. uv pip install -e .
    echo.
    echo Then you can use: tree.bat ^<path^>
    echo.
    pause
    exit /b 1
)

REM If we have an interactive input, use it
if defined input (
    "%SCRIPT_DIR%.venv\Scripts\python.exe" -m print_folder_structure "!input!" --ascii
) else (
    "%SCRIPT_DIR%.venv\Scripts\python.exe" -m print_folder_structure %*
)

REM Pause only if there was an error and we're in interactive mode
if errorlevel 1 (
    if defined input (
        echo.
        echo An error occurred. Press any key to continue...
        pause >nul
    )
) else (
    if defined input (
        echo.
        echo Done! Press any key to continue...
        pause >nul
    )
)