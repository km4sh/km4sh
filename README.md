# km - Natural Language Command Line Tool

A powerful command-line tool that converts natural language instructions into shell commands and executes them safely. Supports both Chinese and English interfaces with intelligent AI processing.

## ✨ Features

- 🗣️ **Natural Language Input**: Support for both Chinese and English instructions
- 🤖 **AI-Powered**: Based on DeepSeek API for intelligent command generation  
- 🔍 **Command Analysis**: Automatic analysis and explanation of generated commands
- 🔒 **Safety First**: Built-in safety checks for dangerous operations
- 🌍 **Multilingual**: Full internationalization support (Chinese/English)
- 🎨 **User-Friendly**: Clean interface with emoji icons and clear formatting
- ⚡ **Fast & Reliable**: Quick response and execution feedback

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd km4sh
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run installation script**:
   ```bash
   chmod +x scripts/install.sh
   ./scripts/install.sh
   ```

4. **Set up API key**:
   ```bash
   export DEEPSEEK_API_KEY='your-api-key'
   ```
   Add this to your `~/.zshrc` or `~/.bashrc` for persistence.

## 📖 Usage

### Basic Usage

```bash
# English interface (auto-detected)
km "list all image files in current directory"
km "find files modified in last 7 days"

# Chinese interface (auto-detected)
km "列出当前文件夹所有图片文件"
km "查找7天内修改的文件"
```

### Advanced Options

```bash
# Force specific language
km --lang en_US "your instruction"
km --lang zh_CN "你的指令"

# Auto-confirm execution (use with caution)
km --yes "safe command here"

# Show version
km --version
```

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
│   └── locales/           # Language files
│       ├── zh_CN.py       # Chinese messages
│       └── en_US.py       # English messages
├── tests/                 # Test files
│   ├── test_core.py       # Core functionality tests
│   └── test_i18n.py       # Internationalization tests
├── scripts/               # Installation & utility scripts
│   ├── install.sh         # Installation script
│   ├── fix_proxy.sh       # Proxy configuration helper
│   └── km_wrapper.sh      # Proxy-aware wrapper script
├── km.py                  # Main entry point
└── requirements.txt       # Dependencies
```

## 🧪 Testing

Run the test suite:

```bash
# Test core functionality
python tests/test_core.py

# Test internationalization
python tests/test_i18n.py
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

The tool includes comprehensive safety checks:

- ❌ Root directory deletion (`rm -rf /`)
- ❌ Mass file deletion (`rm -rf *`)  
- ❌ Device file operations (`dd if=... of=/dev/...`)
- ❌ Disk formatting (`mkfs`, `fdisk`)
- ❌ Script download and execution (`curl ... | sh`)

Dangerous commands require explicit user confirmation.

## 🤝 Contributing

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
