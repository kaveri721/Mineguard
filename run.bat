@echo off
echo Starting MineGuard-3D Enhanced...
echo.

call venv\Scripts\activate.bat
streamlit run frontend/app.py --server.port 8501 --server.address localhost

if errorlevel 1 (
    echo.
    echo ERROR: Failed to start application
    echo Please run setup.bat first if you haven't already
    pause
    exit /b 1
)
