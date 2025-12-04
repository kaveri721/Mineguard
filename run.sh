#!/bin/bash

echo "Starting MineGuard-3D Enhanced..."
echo

source venv/bin/activate
streamlit run frontend/app.py --server.port 8501 --server.address localhost

if [ $? -ne 0 ]; then
    echo
    echo "ERROR: Failed to start application"
    echo "Please run ./setup.sh first if you haven't already"
    exit 1
fi
