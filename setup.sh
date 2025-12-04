#!/bin/bash

echo "========================================"
echo " MineGuard-3D Enhanced - Setup Script"
echo "========================================"
echo

echo "[1/7] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 not found! Please install Python 3.9 or higher."
    exit 1
fi
python3 --version
echo "✓ Python found"
echo

echo "[2/7] Creating virtual environment..."
python3 -m venv venv
echo "✓ Virtual environment created"
echo

echo "[3/7] Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo

echo "[4/7] Upgrading pip..."
pip install --upgrade pip
echo "✓ Pip upgraded"
echo

echo "[5/7] Installing dependencies (this may take 5-10 minutes)..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "✓ Dependencies installed"
echo

echo "[6/7] Setting up database..."
python database/db_setup.py
echo "✓ Database initialized"
echo

echo "[7/7] Downloading datasets and models..."
python scripts/download_datasets.py
echo "✓ Datasets ready"
echo

echo "========================================"
echo " Setup Complete! 🎉"
echo "========================================"
echo
echo "To run the application:"
echo "  ./run.sh"
echo
