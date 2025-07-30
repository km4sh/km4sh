# km - AI-Powered Natural Language Command Line Tool

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Cross Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)](https://github.com)

**km** is an intelligent command-line tool that transforms natural language instructions into system commands. It supports both English and Chinese, automatically adapts commands for different platforms, and includes built-in safety checks.

## ✨ Features

- 🌐 **Cross-platform**: Works on Windows, Linux, and macOS
- 🗣️ **Natural Language**: Convert plain language to shell commands
- 🌍 **Multilingual**: Full support for English and Chinese
- 🔄 **Smart Adaptation**: Automatically converts Unix commands to Windows equivalents
- 🛡️ **Safety First**: Built-in dangerous command detection
- ⚡ **Easy Installation**: One-click system-wide installation
- 🎯 **Context Aware**: Understands file operations, system tasks, and more

## 🚀 Quick Start

### One-Click Installation

#### Windows Users
```powershell
# PowerShell (Recommended) - Direct execution for proper UTF-8 display
.\scripts\install_windows.ps1

# Alternative: Command Prompt
scripts\install_windows.bat
```

#### Linux/macOS Users
```bash
bash scripts/install_system_unix.sh
```

> **Note**: For best UTF-8 display (emoji and Chinese characters), Windows users should use the direct PowerShell execution method shown above.

### Installation Details

The installation script will:
- ✅ Install Python dependencies automatically
- ✅ Copy km to your system PATH (Windows Apps directory)
- ✅ Create cross-platform command wrapper
- ✅ No PATH modification needed - works immediately
- ✅ No administrator privileges required

### After Installation

1. **Set your API key:**
   ```bash
   export DEEPSEEK_API_KEY='your-api-key'        # Linux/macOS
   set DEEPSEEK_API_KEY=your-api-key             # Windows CMD
   $env:DEEPSEEK_API_KEY='your-api-key'          # Windows PowerShell
   ```

2. **Test the installation:**
   ```bash
   km --version
   ```

### Uninstall

To remove km from your system:

**Windows:**
```powershell
# Simply delete the km.bat file from Windows Apps directory
Remove-Item "$env:LOCALAPPDATA\Microsoft\WindowsApps\km.bat"
```

**Linux/macOS:**
```bash
# Remove from installation directory (varies by script)
sudo rm /usr/local/bin/km  # or wherever it was installed
```

### Troubleshooting

- **Command not found**: Restart your terminal or check if the installation completed successfully
- **API errors**: Make sure your `DEEPSEEK_API_KEY` is set correctly
- **UTF-8 display issues**: Windows users should use `.\scripts\install_windows.ps1` directly

## 💡 Usage Examples

### Basic Commands
```bash
# File operations
km "list all files in current directory"
km "find all Python files"
km "copy all images to backup folder"

# System information
km "show running processes"
km "display disk usage"
km "check network connections"

# Development tasks
km "find all TODO comments in code"
km "show git commit history"
km "run tests in current project"
```

### Chinese Support
```bash
km "列出当前目录所有文件"
km "查找所有Python文件"
km "显示系统进程"
```

### Language Options
```bash
km --lang en_US "your instruction"    # Force English
km --lang zh_CN "你的指令"             # Force Chinese
```

### Safety Mode
```bash
km --yes "mkdir test_folder"          # Skip confirmation for safe commands
```

## 🔧 Configuration

### Environment Variables

- `DEEPSEEK_API_KEY`: Your DeepSeek API key (required)
- `KM_LANG`: Default language (`en_US` or `zh_CN`)
- `KM_SAFE_MODE`: Enable/disable safety checks (`true`/`false`)

### Proxy Support

km automatically detects and handles proxy configurations:

```bash
# Proxy environment variables are automatically detected
export http_proxy=http://proxy.company.com:8080
export https_proxy=http://proxy.company.com:8080
```

## 🛡️ Safety Features

km includes built-in protection against dangerous operations:

- **Command Analysis**: Automatically identifies potentially harmful commands
- **Interactive Confirmation**: Prompts before executing risky operations
- **Platform-Specific Patterns**: Different safety rules for Windows/Unix systems
- **Sandbox Mode**: Option to preview commands without execution

## 🌐 Cross-Platform Support

### Command Translation

km automatically translates Unix commands to Windows equivalents:

| Unix Command | Windows Translation |
|--------------|-------------------|
| `ls -la` | `dir /a` |
| `cat file.txt` | `type file.txt` |
| `grep pattern` | `findstr pattern` |
| `ps aux` | `tasklist` |
| `kill PID` | `taskkill /PID` |

### Shell Detection

- **Windows**: Automatically detects CMD vs PowerShell
- **Linux/macOS**: Supports bash, zsh, fish shells
- **Adaptive Output**: Commands optimized for detected shell

## 📦 Installation Details

### What Gets Installed

The installer performs the following:

1. **Dependency Installation**: Automatically installs required Python packages
2. **Smart Location**: Installs to `%LOCALAPPDATA%\Microsoft\WindowsApps` (already in PATH)
3. **Immediate Availability**: Command works instantly, no terminal restart needed
4. **Unicode Support**: Proper emoji and Chinese character display

### Installation Locations

#### Windows
- **Installation**: `%LOCALAPPDATA%\Microsoft\WindowsApps\km.bat`
- **Advantage**: No PATH modification needed, works immediately

#### Linux/macOS
- **System Install**: `/opt/km`
- **User Install**: `~/.local/share/km`

## 🗑️ Uninstallation

### Windows
Simply delete the file:
```powershell
Remove-Item "$env:LOCALAPPDATA\Microsoft\WindowsApps\km.bat"
```

### Linux/macOS
```bash
# Run the uninstaller script
~/.local/share/km/uninstall.sh      # User install
# or
/opt/km/uninstall.sh               # System install
```

## 🔧 Development Setup

For developers who want to contribute or customize:

```bash
# 1. Clone the repository
git clone <repository-url>
cd km4sh

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run directly
python km.py "your instruction"

# 5. Run tests
python -m pytest tests/
```

## 🧪 Testing

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test categories
python -m pytest tests/test_platform.py      # Platform-specific tests
python -m pytest tests/test_i18n.py          # Internationalization tests
python -m pytest tests/test_core.py          # Core functionality tests

# Run Windows compatibility tests
python tests/test_windows_compatibility.py   # Windows-specific tests
```

## 📋 Requirements

- **Python**: 3.8 or higher
- **Operating System**: Windows 10+, Linux (any modern distro), macOS 10.14+
- **Internet Connection**: Required for AI command generation
- **API Key**: DeepSeek API key (free tier available)

### Python Dependencies

- `openai>=1.0.0`: AI model integration
- `requests>=2.28.0`: HTTP client
- `httpx[socks]`: Advanced HTTP client with proxy support  
- `socksio`: SOCKS proxy support

## 🌟 Advanced Features

### Personalization

km learns from your usage patterns and can be customized:

```bash
km --setup-personalization    # Configure personal preferences
km --show-config              # Display current configuration
```

### Custom Prompts

Create custom command templates:

```bash
km --setup-custom-prompts     # Set up custom instruction templates
```

### Integration Examples

```bash
# Git workflows
km "create a new feature branch called user-auth"
km "commit all changes with message 'add user authentication'"

# Docker operations  
km "build docker image from current directory"
km "run container with port mapping"

# File management
km "backup all documents to external drive"
km "organize photos by date created"
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Workflow

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support & Troubleshooting

### Common Issues

**Installation fails with permission error:**
- Windows: Run installer as Administrator
- Linux/macOS: Use `sudo` or choose user installation mode

**`km` command not found after installation:**
1. Restart your terminal/command prompt
2. Check if installation directory is in PATH
3. On Windows, you may need to log out and back in

**Python environment issues:**
- Ensure Python 3.8+ is installed and in PATH
- On some systems, use `python3` instead of `python`

**API connection issues:**
- Verify your `DEEPSEEK_API_KEY` is set correctly  
- Check your internet connection and proxy settings
- Ensure your API key has sufficient quota

### Getting Help

- 📚 Check the [FAQ](docs/FAQ.md)
- 🐛 Report bugs via [GitHub Issues](issues)
- 💬 Join our [Discord Community](discord-link)
- 📧 Email support: support@km-tool.com

## 🔮 Roadmap

- [ ] Plugin system for custom commands
- [ ] Integration with more AI models
- [ ] Advanced command history and analytics

---

**Made with ❤️ by km4sh**