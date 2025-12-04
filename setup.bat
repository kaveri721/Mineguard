@echo off
echo ========================================
echo  MineGuard-3D Enhanced - Setup Script
echo ========================================
echo.

echo [1/7] Checking Python installation...
py --version
if errorlevel 1 (
    echo ERROR: Python not found! Please install Python 3.9 or higher.
    pause
    exit /b 1
)
echo ✓ Python found
echo.

echo [2/7] Creating virtual environment...
py -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment created
echo.

echo [3/7] Activating virtual environment...
call venv\Scripts\activate.bat
echo ✓ Virtual environment activated
echo.

echo [4/7] Upgrading pip...
python -m pip install --upgrade pip
echo ✓ Pip upgraded
echo.

echo [5/7] Installing dependencies (this may take 5-10 minutes)...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo ✓ Dependencies installed
echo.

echo [6/7] Setting up database...
python database/db_setup.py
echo ✓ Database initialized
echo.

echo [7/7] Downloading datasets and models...
python scripts/download_datasets.py
echo ✓ Datasets ready
echo.

echo ========================================
echo  Setup Complete! 🎉
echo ========================================
echo.
echo To run the application:
echo   1. Double-click run.bat
echo   OR
echo   2. Run: streamlit run frontend/app.py
echo.
pause
