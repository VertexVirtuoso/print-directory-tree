@echo off
REM Print Folder Structure - Windows Setup Script
REM This script sets up the development environment and installs the tool

echo.
echo  Print Folder Structure - Setup
echo  ==============================
echo.

REM Check if uv is installed
where uv >nul 2>nul
if errorlevel 1 (
    echo [ERROR] uv is not installed or not in PATH
    echo.
    echo Please install uv first:
    echo   Visit: https://docs.astral.sh/uv/getting-started/installation/
    echo   Or run: curl -LsSf https://astral.sh/uv/install.sh ^| sh
    echo.
    pause
    exit /b 1
)

echo [1/4] uv is installed ✓
echo.

REM Create virtual environment
echo [2/4] Creating virtual environment...
uv venv
if errorlevel 1 (
    echo [ERROR] Failed to create virtual environment
    pause
    exit /b 1
)
echo Virtual environment created ✓
echo.

REM Install the package
echo [3/4] Installing print-folder-structure...
uv pip install -e .
if errorlevel 1 (
    echo [ERROR] Failed to install package
    pause
    exit /b 1
)
echo Package installed ✓
echo.

REM Test the installation
echo [4/4] Testing installation...
.venv\Scripts\python.exe -m print_folder_structure . --max-depth 1 --ascii
if errorlevel 1 (
    echo [ERROR] Installation test failed
    pause
    exit /b 1
)
echo.
echo Installation test passed ✓
echo.

REM Show usage instructions
echo  Setup Complete!
echo  ===============
echo.
echo  You can now use the tool in several ways:
echo.
echo  1. Batch files (recommended for Windows):
echo     pfs.bat .                    # Simple launcher
echo     tree.bat .                   # Interactive launcher
echo.
echo  2. Direct Python module:
echo     .venv\Scripts\python.exe -m print_folder_structure .
echo.
echo  3. Installed commands (if .venv\Scripts is in PATH):
echo     pfs .
echo     tree .
echo     print-folder-structure .
echo.
echo  Examples:
echo     pfs.bat . --ascii           # ASCII mode
echo     tree.bat . -d 3             # Depth limit
echo     pfs.bat . --clipboard       # Copy to clipboard
echo.
echo Press any key to continue...
pause >nul