@echo off
setlocal enabledelayedexpansion
title GitHub Uploader - AI Legal Advisor PRO
echo ========================================================
echo       AI LEGAL ADVISOR PRO - GITHUB REPO UPLOADER       
echo ========================================================
echo.
cd /d "%~dp0"

:: Check if git exists
where git >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [!] Git was not found in your system PATH.
    echo [*] Attempting to install Git via Windows Package Manager...
    echo.
    winget install --id Git.Git -e --source winget
    if %ERRORLEVEL% neq 0 (
        echo [ERROR] Could not install Git automatically.
        echo Please download and install Git from: https://git-scm.com/download/win
        echo Then run this script again.
        pause
        exit /b 1
    )
    echo [OK] Git installed successfully! Please restart this window.
    pause
    exit /b 0
)

echo [OK] Git detected on your computer.
echo.
echo Please create a new empty repository on GitHub first:
echo 👉 https://github.com/new
echo.
set /p REPO_URL="Enter your GitHub repository URL (e.g. https://github.com/username/ai-legal-advisor-pro.git): "

if "%REPO_URL%"=="" (
    echo [ERROR] No URL entered. Exiting...
    pause
    exit /b 1
)

echo.
echo [*] Initializing Git repository...
git init
git add .
git commit -m "Initial commit: AI Legal Advisor PRO full-stack legal intelligence suite"
git branch -M main

:: Check if origin already exists
git remote remove origin >nul 2>&1
git remote add origin %REPO_URL%

echo.
echo [*] Pushing project files to GitHub...
git push -u origin main

if %ERRORLEVEL% equ 0 (
    echo.
    echo ========================================================
    echo  SUCCESS! Your project is now live on GitHub:
    echo  %REPO_URL%
    echo ========================================================
) else (
    echo.
    echo [!] Push failed. If this is a private repo or requires sign-in,
    echo     GitHub may prompt you in your browser or terminal to authenticate.
)

echo.
pause
