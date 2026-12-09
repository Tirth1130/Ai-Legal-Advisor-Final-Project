@echo off
setlocal enabledelayedexpansion

title AI Legal Advisor PRO Server

echo =========================================================
echo            AI LEGAL ADVISOR BACKEND SERVER              
echo =========================================================
echo.

cd /d "%~dp0"

set "PY_CMD="

:: 1. Prefer direct Python 3.10 path if installed
if exist "%LOCALAPPDATA%\Programs\Python\Python310\python.exe" (
    set "PY_CMD=%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
    goto :FOUND
)

:: 2. Check if py launcher works with Python 3.10
py -3.10 --version >nul 2>&1
if %ERRORLEVEL% equ 0 (
    set "PY_CMD=py -3.10"
    goto :FOUND
)

:: 3. Check if py launcher works
py --version >nul 2>&1
if %ERRORLEVEL% equ 0 (
    set "PY_CMD=py"
    goto :FOUND
)

:: 4. Fallback to python in PATH
python --version >nul 2>&1
if %ERRORLEVEL% equ 0 (
    set "PY_CMD=python"
    goto :FOUND
)

echo [ERROR] Python was not found on your system!
echo Please ensure Python 3.10+ is installed.
pause
exit /b 1

:FOUND
echo [OK] Using Python: %PY_CMD%
echo.

set "PORT=8005"
if not "%~1"=="" set "PORT=%~1"

:: Safely terminate any stale process holding the port without nested parentheses in batch blocks
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :%PORT% ^| findstr LISTENING') do taskkill /F /PID %%a >nul 2>&1

echo [OK] Checking Python dependencies...
%PY_CMD% -c "import fastapi, uvicorn, httpx" >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [INFO] Installing required dependencies...
    %PY_CMD% -m pip install -r requirements.txt --quiet --no-warn-script-location
)

echo.
echo =========================================================
echo  SERVER READY:
echo  - Interactive Web App : http://127.0.0.1:%PORT%/
echo  - Swagger API Docs    : http://127.0.0.1:%PORT%/docs
echo  - System Health Status: http://127.0.0.1:%PORT%/status
echo =========================================================
echo.
echo Launching your default browser in 2 seconds...
echo Press Ctrl+C in this console window anytime to stop the server.
echo.

:: Automatically open browser after 2 seconds in background
start "" cmd /c "timeout /t 2 /nobreak >nul & start http://127.0.0.1:%PORT%/"

%PY_CMD% -m uvicorn main:app --host 127.0.0.1 --port %PORT% --reload

pause
