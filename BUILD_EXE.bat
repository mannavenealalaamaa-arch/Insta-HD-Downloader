@echo off
title Build Windows EXE
cd /d "%~dp0"
python -m pip install pyinstaller
python -m PyInstaller --noconfirm --onefile --windowed --name InstaHDDownloader insta_hd_downloader.py
echo.
echo EXE location: dist\InstaHDDownloader.exe
pause
