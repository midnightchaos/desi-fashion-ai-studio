# Run the DSI application in PowerShell with venv activated

# Set location to the script directory
Set-Location $PSScriptRoot

# Check if venv exists
if (Test-Path "venv\Scripts\Activate.ps1") {
    # Activate the virtual environment
    . venv\Scripts\Activate.ps1
    
    Write-Host "Environment activated." -ForegroundColor Cyan
    
    # Run the main application
    python src\main.py
} else {
    Write-Error "Virtual environment not found at venv\Scripts\Activate.ps1"
}

# Keep window open if run via double-click
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
