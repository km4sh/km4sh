# 首先设置UTF-8编码 - 必须在任何输出之前
$OutputEncoding = [Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
chcp 65001 >$null

# km - 直接安装到Windows Apps目录
# km - Direct installation to Windows Apps directory

Write-Host ">> Installing km to Windows Apps directory..." -ForegroundColor Green
Write-Host ""

# 检查Python安装
Write-Host ">> Checking Python installation..." -ForegroundColor Blue
try {
    $pythonVersion = python --version 2>$null
    Write-Host "[OK] Found $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python 3 is required but not found" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# 获取当前脚本目录和项目根目录
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$ProjectRoot = Split-Path -Parent $ScriptDir

# 安装位置：Windows Apps目录
$InstallDir = "$env:LOCALAPPDATA\Microsoft\WindowsApps"

Write-Host "📍 Installing to: $InstallDir" -ForegroundColor Green
Write-Host "💡 This directory is already in your PATH!" -ForegroundColor Cyan
Write-Host ""

# 安装Python依赖
Write-Host "📦 Installing Python dependencies..." -ForegroundColor Blue
try {
    pip install --upgrade pip | Out-Null
    pip install "openai>=1.0.0" "requests>=2.28.0" "httpx[socks]" socksio | Out-Null
    Write-Host "✅ Dependencies installed successfully" -ForegroundColor Green
} catch {
    Write-Host "❌ Failed to install Python dependencies" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# 创建km.bat文件
Write-Host "🔧 Creating km command..." -ForegroundColor Blue

$batContent = @"
@echo off
REM km command - AI-powered natural language command line tool
chcp 65001 >nul 2>&1
python "$ProjectRoot\km.py" %*
"@

$batPath = Join-Path $InstallDir "km.bat"
# 使用UTF-8无BOM编码保存文件
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText($batPath, $batContent, $utf8NoBom)

Write-Host "✅ Created km.bat in Windows Apps directory" -ForegroundColor Green

# 验证安装
Write-Host ""
Write-Host "🔍 Verifying installation..." -ForegroundColor Blue

if (Test-Path $batPath) {
    Write-Host "✅ km.bat created successfully" -ForegroundColor Green
    
    # 测试命令
    try {
        $result = & $batPath --version 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ km command is working!" -ForegroundColor Green
            Write-Host "   $result" -ForegroundColor White
        } else {
            Write-Host "⚠️  km command created but may need API key setup" -ForegroundColor Yellow
        }
    } catch {
        Write-Host "⚠️  km command created but needs environment setup" -ForegroundColor Yellow
    }
} else {
    Write-Host "❌ Installation verification failed" -ForegroundColor Red
}

Write-Host ""
Write-Host "✅ Installation completed successfully!" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Installation Summary:" -ForegroundColor Yellow
Write-Host "   📍 Installed to: $InstallDir" -ForegroundColor White
Write-Host "   🎯 Installation type: Windows Apps (no PATH change needed)" -ForegroundColor White
Write-Host "   🔧 Command available immediately: km" -ForegroundColor White
Write-Host ""
Write-Host "🎯 Next Steps:" -ForegroundColor Yellow
Write-Host "   1. Set your API key: `$env:DEEPSEEK_API_KEY='your-api-key'" -ForegroundColor Cyan
Write-Host "   2. Try it now: km --version" -ForegroundColor Cyan
Write-Host ""
Write-Host "💡 Usage Examples:" -ForegroundColor Yellow
Write-Host "   km 'list all files in current directory'" -ForegroundColor Cyan
Write-Host "   km 'find all Python files'" -ForegroundColor Cyan
Write-Host "   km --lang zh_CN '列出当前目录所有文件'" -ForegroundColor Cyan
Write-Host ""
Write-Host "🎉 Ready to use! No terminal restart needed!" -ForegroundColor Green

# 立即测试
Write-Host ""
Write-Host "🧪 Quick test:" -ForegroundColor Blue
try {
    km --version
    Write-Host "🎉 Perfect! km is working!" -ForegroundColor Green
} catch {
    Write-Host "⚠️  Command available, but may need API key setup" -ForegroundColor Yellow
}

Read-Host "Press Enter to continue"
