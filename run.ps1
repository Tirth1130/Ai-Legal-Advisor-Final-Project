# =========================================================
# AI LEGAL ADVISOR PRO - POWERSHELL RUNNER
# =========================================================
Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host "            AI LEGAL ADVISOR PRO SERVER                  " -ForegroundColor Cyan
Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host ""

Set-Location $PSScriptRoot

# Locate working Python
$pyCmd = $null
$directPy = "$env:LOCALAPPDATA\Programs\Python\Python310\python.exe"

if (Test-Path $directPy) {
    $pyCmd = $directPy
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $pyCmd = "py"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $pyCmd = "python"
}

if (-not $pyCmd) {
    Write-Host "[ERROR] Could not find Python on your system." -ForegroundColor Red
    Write-Host "Please ensure Python 3.10+ is installed."
    Read-Host "Press Enter to exit..."
    exit 1
}

Write-Host "[OK] Using Python: $pyCmd" -ForegroundColor Green
$port = 8005

# Free port if occupied
$conn = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
if ($conn) {
    Write-Host "[INFO] Freeing port $port..." -ForegroundColor Yellow
    Stop-Process -Id $conn.OwningProcess -Force -ErrorAction SilentlyContinue
}

# Check dependencies
Write-Host "[OK] Checking Python dependencies..." -ForegroundColor Green
& $pyCmd -c "import fastapi, uvicorn, httpx" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "[INFO] Installing dependencies..." -ForegroundColor Yellow
    & $pyCmd -m pip install -r requirements.txt --quiet --no-warn-script-location
}

Write-Host ""
Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host " SERVER READY:" -ForegroundColor Green
Write-Host " - Interactive Web App : http://127.0.0.1:$port/" -ForegroundColor White
Write-Host " - Swagger API Docs    : http://127.0.0.1:$port/docs" -ForegroundColor White
Write-Host " - System Health Status: http://127.0.0.1:$port/status" -ForegroundColor White
Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Launching default browser in 2 seconds..." -ForegroundColor Gray
Write-Host "Press Ctrl+C anytime to stop the server." -ForegroundColor Gray
Write-Host ""

Start-Job -ScriptBlock {
    param($p)
    Start-Sleep -Seconds 2
    Start-Process "http://127.0.0.1:$p/"
} -ArgumentList $port | Out-Null

& $pyCmd -m uvicorn main:app --host 127.0.0.1 --port $port --reload

