# Insta HD Downloader (Windows)

## Features
- Paste an Instagram URL and download the highest quality media yt-dlp can access.
- Supports compatible public post/carousel/reel media.
- Choose a save folder.
- Optional cookies.txt for content your own logged-in browser account is allowed to view.

## Setup
1. Install Python 3.11+ for Windows from https://www.python.org/downloads/
2. During installation, tick **Add Python to PATH**.
3. Extract this folder.
4. Double-click `INSTALL.bat`.
5. Double-click `START.bat`.

## Build a standalone EXE
After setup, double-click `BUILD_EXE.bat`. The executable will be created at:
`dist\InstaHDDownloader.exe`

Build the EXE on Windows for a Windows executable.

## Important limitations
- "Highest" means the best quality made available by Instagram to the account/session and supported extractor; it cannot restore detail that was never uploaded.
- Instagram changes its website frequently. If a download stops working, update yt-dlp with:
  `python -m pip install -U yt-dlp`
- Some posts require a logged-in session. Export cookies only from your own browser/account using a trusted local method, then select the cookies.txt file. Never share your cookies file; it grants account access.
- This tool does not bypass private-account permissions, paywalls, DRM, or other access controls. Use only content you own or have permission to download, and follow Instagram's terms and applicable copyright law.
