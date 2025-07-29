@echo off
REM km installation script for Windows
echo 🚀 Installing km command line tool for Windows...

REM Check Python installation
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Error: Please install Python 3 first
    echo 📥 Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

REM Create batch wrapper for Windows
echo @echo off > km.bat
echo python "%~dp0km.py" %%* >> km.bat

REM Add to PATH (requires admin privileges)
echo ✅ Installation completed!
echo.
echo 📋 Setup instructions:
echo 1. Set environment variable: set DEEPSEEK_API_KEY=your-api-key
echo 2. Add current directory to PATH or use full path
echo 3. Usage examples:
echo    km "list all files in current directory"
echo    km "查找所有图片文件"
echo    km --lang en_US "your instruction"
echo    km --lang zh_CN "你的指令"
echo    km --yes "safe command"
echo.
echo 🔧 To add to PATH permanently:
echo    - Add current directory to system PATH
echo    - Or copy km.bat to a directory already in PATH
echo.
echo 🧪 Run tests:
echo    python tests\test_platform.py
echo    python tests\test_core.py
echo    python tests\test_i18n.py
echo.
echo 🌟 For PowerShell users: Use km.ps1 instead
pause
