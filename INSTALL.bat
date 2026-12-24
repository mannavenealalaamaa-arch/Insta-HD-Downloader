@echo off
title Insta HD Downloader - Setup
python --version >nul 2>&1
if errorlevel 1 (
  echo Python 3 is not installed. Install Python 3.11 or newer from python.org
  echo During setup, enable "Add Python to PATH".
  pause
  exit /b 1
)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if errorlevel 1 (
  echo Installation failed. Check your internet connection.
  pause
  exit /b 1
)
echo Setup complete. Run START.bat
pause
