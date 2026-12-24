@echo off
cd /d "%~dp0"
python insta_hd_downloader.py
if errorlevel 1 pause
