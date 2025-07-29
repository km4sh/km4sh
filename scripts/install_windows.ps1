# km installation script for PowerShell
Write-Host "🚀 Installing km command line tool for PowerShell..." -ForegroundColor Green

# Check Python installation
try {
    $pythonVersion = python --version 2>$null
    Write-Host "✅ Python detected: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Error: Please install Python 3 first" -ForegroundColor Red
    Write-Host "📥 Download from: https://www.python.org/downloads/" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Install dependencies
Write-Host "📦 Installing dependencies..." -ForegroundColor Blue
try {
    pip install -r requirements.txt
    Write-Host "✅ Dependencies installed successfully" -ForegroundColor Green
} catch {
    Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Create PowerShell wrapper
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$kmScript = Join-Path $scriptDir "km.py"

$wrapperContent = @"
# km PowerShell wrapper
param(
    [Parameter(ValueFromRemainingArguments=`$true)]
    [string[]]`$Arguments
)

python "$kmScript" @Arguments
"@

$wrapperContent | Out-File -FilePath "km.ps1" -Encoding UTF8

Write-Host "✅ Installation completed!" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Setup instructions:" -ForegroundColor Yellow
Write-Host "1. Set environment variable: `$env:DEEPSEEK_API_KEY='your-api-key'" -ForegroundColor White
Write-Host "2. Add current directory to PATH or use full path" -ForegroundColor White
Write-Host "3. Usage examples:" -ForegroundColor White
Write-Host "   .\km.ps1 'list all files in current directory'" -ForegroundColor Cyan
Write-Host "   .\km.ps1 '查找所有图片文件'" -ForegroundColor Cyan
Write-Host "   .\km.ps1 --lang en_US 'your instruction'" -ForegroundColor Cyan
Write-Host "   .\km.ps1 --lang zh_CN '你的指令'" -ForegroundColor Cyan
Write-Host "   .\km.ps1 --yes 'safe command'" -ForegroundColor Cyan
Write-Host ""
Write-Host "🔧 To add to PATH permanently:" -ForegroundColor Yellow
Write-Host "   `$env:PATH += ';' + (Get-Location)" -ForegroundColor Cyan
Write-Host ""
Write-Host "🧪 Run tests:" -ForegroundColor Yellow
Write-Host "   python tests\test_platform.py" -ForegroundColor Cyan
Write-Host "   python tests\test_core.py" -ForegroundColor Cyan
Write-Host "   python tests\test_i18n.py" -ForegroundColor Cyan

Read-Host "Press Enter to continue"
