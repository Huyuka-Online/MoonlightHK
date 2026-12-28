@echo off
cd /d "%~dp0"
if not exist portable.dat (
    echo Portable marker missing. Please extract the entire package.
    pause
    exit /b 1
)
start "" "%~dp0Moonlight.exe" %*
