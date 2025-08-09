# km - 自然语言命令行工具 / Natural Language Command Tool

[中文](#中文) | [English](#english)

---

## 中文

### 🎯 项目简介

**km** 是一个智能命令行工具，能够将中文自然语言指令转换为对应的shell命令并执行。无论你使用的是 Windows、macOS 还是 Linux，km 都能理解你的意图并生成适合当前操作系统的命令。

### ✨ 主要特性

- 🌍 **跨平台支持**: 支持 Windows (CMD/PowerShell)、macOS 和 Linux (Bash/Zsh)
- 🗣️ **自然语言交互**: 使用中文或英文自然语言描述你想要执行的操作
- 🔒 **安全执行**: 执行前会显示生成的命令，让你确认后再执行
- 🌐 **多语言支持**: 支持中文和英文界面
- 🎨 **个性化配置**: 支持用户偏好设置和命令别名
- 🔧 **代理支持**: 内置网络代理配置功能

### 🚀 快速开始

#### 安装要求

- Python 3.8 或更高版本
- 有效的 DeepSeek API Key

#### 安装方法

**方法一：通过 pip 安装（推荐）**

1. **安装 km4sh**
```bash
pip install km4sh
```

2. **配置 API Key**
```bash
export DEEPSEEK_API_KEY="your_deepseek_api_key"
```

3. **直接使用**
```bash
km "列出当前目录下的所有图片文件"
# 或者
km4sh "列出当前目录下的所有图片文件"
```

**方法二：从源码安装**

1. **克隆仓库**
```bash
git clone https://github.com/km4sh/km4sh.git
cd km4sh
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **配置 API Key**
```bash
export DEEPSEEK_API_KEY="your_deepseek_api_key"
```

4. **运行工具**
```bash
km "列出当前目录下的所有图片文件"
```

### 📖 使用方法

#### 基本语法
```bash
km "你的指令"
# 或者
km4sh "你的指令"
```

#### 使用示例

```bash
# 文件操作
km "列出当前目录下的所有Python文件"
km "删除所有临时文件"
km "将所有图片文件移动到images目录"

# 系统信息
km "查看系统内存使用情况"
km "显示当前运行的进程"
km "检查磁盘空间"

# 网络操作
km "测试网络连接"
km "下载指定网址的文件"
km "查看网络接口信息"

# Git操作
km "提交所有更改并推送到远程仓库"
km "查看最近的提交记录"
km "创建新分支"
```

### 🛠️ 高级配置

#### 环境变量
- `DEEPSEEK_API_KEY`: DeepSeek API密钥（必需）
- `KM_LANGUAGE`: 界面语言 (zh_CN/en_US，默认: zh_CN)
- `KM_CONFIRM`: 是否需要确认执行 (true/false，默认: true)

### 🧪 开发和测试

#### 安装开发依赖
```bash
pip install -e ".[dev]"
```

#### 运行测试
```bash
pytest
```

#### 代码格式化
```bash
black src/ tests/
isort src/ tests/
```

### 📁 项目结构

```
km4sh/
├── src/km/           # 核心源码
│   ├── core.py       # 主要功能实现
│   ├── i18n.py       # 国际化支持
│   ├── platform.py   # 平台检测
│   ├── proxy.py      # 代理配置
│   └── locales/      # 语言文件
├── tests/            # 测试文件
├── scripts/          # 辅助脚本
└── km.py            # 主程序入口
```

### 🤝 贡献指南

欢迎提交 Issues 和 Pull Requests！

1. Fork 本仓库
2. 创建你的功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交你的更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 打开 Pull Request

### 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

---

## English

### 🎯 Project Overview

**km** is an intelligent command-line tool that converts natural language instructions into corresponding shell commands and executes them. Whether you're using Windows, macOS, or Linux, km understands your intent and generates commands suitable for your current operating system.

### ✨ Key Features

- 🌍 **Cross-platform Support**: Works on Windows (CMD/PowerShell), macOS, and Linux (Bash/Zsh)
- 🗣️ **Natural Language Interface**: Describe operations using natural Chinese or English
- 🔒 **Safe Execution**: Shows generated commands before execution for your confirmation
- 🌐 **Multi-language Support**: Supports both Chinese and English interfaces
- 🎨 **Personalization**: User preference settings and command aliases
- 🔧 **Proxy Support**: Built-in network proxy configuration

### 🚀 Quick Start

#### Requirements

- Python 3.8 or higher
- Valid DeepSeek API Key

#### Installation

**Method 1: Install via pip (Recommended)**

1. **Install km4sh**
```bash
pip install km4sh
```

2. **Configure API Key**
```bash
export DEEPSEEK_API_KEY="your_deepseek_api_key"
```

3. **Use directly**
```bash
km "list all image files in current directory"
# or
km4sh "list all image files in current directory"
```

**Method 2: Install from source**

1. **Clone the repository**
```bash
git clone https://github.com/km4sh/km4sh.git
cd km4sh
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure API Key**
```bash
export DEEPSEEK_API_KEY="your_deepseek_api_key"
```

4. **Run the tool**
```bash
km "list all image files in current directory"
```

### 📖 Usage

#### Basic Syntax
```bash
km "your instruction"
# or
km4sh "your instruction"
```

#### Examples

```bash
# File operations
km "list all Python files in current directory"
km "delete all temporary files"
km "move all image files to images directory"

# System information
km "show memory usage"
km "display running processes"
km "check disk space"

# Network operations
km "test network connectivity"
km "download file from URL"
km "show network interface information"

# Git operations
km "commit all changes and push to remote"
km "show recent commit history"
km "create new branch"
```

### 🛠️ Advanced Configuration

#### Environment Variables
- `DEEPSEEK_API_KEY`: DeepSeek API key (required)
- `KM_LANGUAGE`: Interface language (zh_CN/en_US, default: zh_CN)
- `KM_CONFIRM`: Whether confirmation is required (true/false, default: true)

### 🧪 Development and Testing

#### Install development dependencies
```bash
pip install -e ".[dev]"
```

#### Run tests
```bash
pytest
```

#### Code formatting
```bash
black src/ tests/
isort src/ tests/
```

### 📁 Project Structure

```
km4sh/
├── src/km/           # Core source code
│   ├── core.py       # Main functionality
│   ├── i18n.py       # Internationalization
│   ├── platform.py   # Platform detection
│   ├── proxy.py      # Proxy configuration
│   └── locales/      # Language files
├── tests/            # Test files
├── scripts/          # Helper scripts
└── km.py            # Main program entry
```

### 🤝 Contributing

Issues and Pull Requests are welcome!

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.