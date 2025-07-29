# km - Cross-Platform Natural Language Command Tool

A powerful cross-platform command-line tool that converts natural language instructions into shell commands and executes them safely. Supports Windows (CMD/PowerShell), Linux, and macOS with both Chinese and English interfaces and intelligent AI processing.

## ✨ Features

- 🗣️ **Natural Language Input**: Support for both Chinese and English instructions
- 🤖 **AI-Powered**: Based on DeepSeek API for intelligent command generation  
- 🌐 **Cross-Platform**: Works seamlessly on Windows (CMD/PowerShell), Linux, and macOS
- � **Smart Adaptation**: Automatically adapts commands to your operating system
- �🔍 **Command Analysis**: Automatic analysis and explanation of generated commands
- 🔒 **Safety First**: Built-in safety checks for dangerous operations with platform-specific patterns
- 🌍 **Multilingual**: Full internationalization support (Chinese/English)
- 🎨 **User-Friendly**: Clean interface with emoji icons and clear formatting
- ⚡ **Fast & Reliable**: Quick response and execution feedback

## 🖥️ Platform Support

| Platform | Shell Support | Status |
|----------|---------------|---------|
| **Windows** | CMD, PowerShell | ✅ Full Support |
| **Linux** | Bash, Zsh, Fish | ✅ Full Support |
| **macOS** | Bash, Zsh, Fish | ✅ Full Support |

### Command Adaptation Examples

| Natural Language | Windows CMD | Windows PowerShell | Linux/macOS |
|------------------|-------------|-------------------|-------------|
| "list all files" | `dir` | `Get-ChildItem` | `ls -la` |
| "remove file" | `del file.txt` | `Remove-Item file.txt` | `rm file.txt` |
| "copy folder" | `xcopy /e src dest` | `Copy-Item -Recurse src dest` | `cp -r src dest` |
| "find text" | `findstr "text" file` | `Select-String "text" file` | `grep "text" file` |

## 🚀 Installation

### ⚡ One-Click Installation (Recommended)

**Linux/macOS:**
```bash
# Clone and install in one step
git clone <repository-url> km4sh && cd km4sh && chmod +x scripts/install_oneclick.sh && ./scripts/install_oneclick.sh
```

**Or manually:**
```bash
git clone <repository-url>
cd km4sh
chmod +x scripts/install_oneclick.sh
./scripts/install_oneclick.sh
```

This will automatically:
- ✅ Check Python and pip installation
- ✅ Install dependencies
- ✅ Create km command in your PATH
- ✅ Setup instructions for API key
- ✅ Test the installation

### 📦 Manual Installation

#### Universal Installation (All Platforms)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd km4sh
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Platform-Specific Installation

#### 🐧 Linux / 🍎 macOS
```bash
chmod +x scripts/install.sh
./scripts/install.sh
```

#### 🪟 Windows

**Using Command Prompt:**
```cmd
scripts\install_windows.bat
```

**Using PowerShell:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\scripts\install_windows.ps1
```

### 🔑 API Key Setup

Set your DeepSeek API key as an environment variable:

**Linux/macOS:**
```bash
export DEEPSEEK_API_KEY='your-api-key'
# Add to ~/.zshrc or ~/.bashrc for persistence
```

**Windows CMD:**
```cmd
set DEEPSEEK_API_KEY=your-api-key
# For persistence: setx DEEPSEEK_API_KEY "your-api-key"
```

**Windows PowerShell:**
```powershell
$env:DEEPSEEK_API_KEY='your-api-key'
# For persistence: [Environment]::SetEnvironmentVariable("DEEPSEEK_API_KEY", "your-api-key", "User")
```

## 📖 Usage

### Basic Usage

**All Platforms:**
```bash
# English interface (auto-detected)
km "list all image files in current directory"
km "find files modified in last 7 days"

# Chinese interface (auto-detected)  
km "列出当前文件夹所有图片文件"
km "查找7天内修改的文件"
```

**Windows-Specific:**
```cmd
REM Using batch file
km.bat "copy all text files to backup folder"

REM Using PowerShell
.\km.ps1 "显示系统进程"
```

### Advanced Options

```bash
# Force specific language
km --lang en_US "your instruction"
km --lang zh_CN "你的指令"

# Auto-confirm execution (use with caution)
km --yes "safe command here"

# Show version and platform info
km --version
```

### Platform Detection

The tool automatically detects your platform and adapts commands accordingly:

- **Windows CMD**: Uses `dir`, `del`, `copy`, `move` commands
- **Windows PowerShell**: Uses `Get-ChildItem`, `Remove-Item`, `Copy-Item` cmdlets  
- **Linux/macOS**: Uses standard Unix commands like `ls`, `rm`, `cp`, `mv`

### Environment Variables

- `KM_LANG`: Set interface language (`zh_CN`, `en_US`)
- `DEEPSEEK_API_KEY`: Your DeepSeek API key (required)
- `LANG`: System locale (used for auto-detection)

## 🏗️ Project Structure

```
km4sh/
├── src/km/                 # Main package
│   ├── __init__.py        # Package initialization
│   ├── core.py            # Core functionality
│   ├── i18n.py            # Internationalization
│   ├── platform.py        # Cross-platform support
│   └── locales/           # Language files
│       ├── zh_CN.py       # Chinese messages
│       └── en_US.py       # English messages
├── tests/                 # Test files
│   ├── test_core.py       # Core functionality tests
│   ├── test_i18n.py       # Internationalization tests
│   └── test_platform.py   # Cross-platform tests
├── scripts/               # Installation & utility scripts
│   ├── install.sh         # Unix installation script
│   ├── install_windows.bat # Windows batch installer
│   ├── install_windows.ps1 # Windows PowerShell installer
│   ├── fix_proxy.sh       # Proxy configuration helper
│   └── km_wrapper.sh      # Proxy-aware wrapper script
├── km.py                  # Main entry point
└── requirements.txt       # Dependencies
```

## 🧪 Testing

Run the test suite on any platform:

```bash
# Test core functionality
python tests/test_core.py

# Test internationalization
python tests/test_i18n.py

# Test cross-platform functionality
python tests/test_platform.py
```

**Windows-specific testing:**
```cmd
REM Using Command Prompt
python tests\test_platform.py

REM Using PowerShell  
python tests/test_platform.py
```

## 🌍 Internationalization

The tool automatically detects your system language:

- **Chinese (zh_CN)**: For Chinese-speaking users
- **English (en_US)**: For English-speaking users  
- **Auto-detection**: Based on `LANG`, `LC_ALL`, or `KM_LANG` environment variables

## 🔧 Troubleshooting

### Proxy Issues

If you encounter proxy-related errors:

```bash
# Option 1: Run proxy fix script
./scripts/fix_proxy.sh

# Option 2: Install proxy support
pip install httpx[socks] socksio

# Option 3: Temporarily disable proxy
unset http_proxy https_proxy all_proxy && km "your instruction"
```

### API Key Issues

Ensure your DeepSeek API key is properly configured:

```bash
echo $DEEPSEEK_API_KEY  # Should display your key
```

## 📊 Safety Features

The tool includes comprehensive safety checks with platform-specific patterns:

### Unix/Linux/macOS:
- ❌ Root directory deletion (`rm -rf /`)
- ❌ Mass file deletion (`rm -rf *`)  
- ❌ Device file operations (`dd if=... of=/dev/...`)
- ❌ Disk formatting (`mkfs`, `fdisk`)
- ❌ Script download and execution (`curl ... | sh`)

### Windows:
- ❌ Drive formatting (`format c:`)
- ❌ System file deletion (`del /s *`)
- ❌ Registry manipulation (`reg delete HKEY...`)
- ❌ User account deletion (`net user ... delete`)
- ❌ Dangerous PowerShell operations

Dangerous commands require explicit user confirmation across all platforms.

## � Development & Testing

### Running Tests

**Functional Tests (No API key required):**
```bash
python tests/functional_test.py
```

**Unit Tests (if pytest is installed):**
```bash
pytest tests/ -v
```

**Code Cleanup:**
```bash
bash scripts/cleanup.sh
```

### GitHub Actions

This project includes comprehensive CI/CD workflows:

- **Multi-Platform Testing**: Tests on Ubuntu, Windows, and macOS
- **Python Version Matrix**: Tests on Python 3.8-3.12
- **Code Quality Checks**: Linting, formatting, and type checking
- **Integration Tests**: Full functionality testing
- **Documentation Tests**: Ensures examples work correctly

### Development Setup

1. Clone the repository
2. Install development dependencies:
   ```bash
   pip install -r requirements.txt
   # Optional: pytest black isort flake8 mypy
   ```
3. Run tests to ensure everything works:
   ```bash
   python tests/functional_test.py
   ```
4. Make your changes
5. Run cleanup script:
   ```bash
   bash scripts/cleanup.sh
   ```
6. Commit and push

## �🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality  
4. Ensure all tests pass
5. Submit a pull request

## 📄 License

This project is open source. Please check the license file for details.

## 🙏 Acknowledgments

- **DeepSeek API** for natural language processing
- **OpenAI Library** for API integration
- **Open Source Community** for inspiration and tools
