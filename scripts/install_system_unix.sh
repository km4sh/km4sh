#!/bin/bash
# km - One-click installation script for Linux/macOS
# This script installs km as a system-wide command

set -e

echo "🚀 Installing km command line tool (System-wide installation)..."
echo

# Check if running as root
if [[ $EUID -eq 0 ]]; then
    INSTALL_MODE="system"
    INSTALL_DIR="/opt/km"
    BIN_DIR="/usr/local/bin"
    echo "🔧 Installing system-wide (requires root privileges)"
else
    echo "⚠️  This script can install system-wide (requires sudo) or for current user only."
    echo "💡 Choose installation mode:"
    echo "   1) System-wide installation (recommended, requires sudo)"
    echo "   2) Current user only"
    read -p "Enter your choice (1/2): " choice
    
    case $choice in
        1)
            INSTALL_MODE="system"
            INSTALL_DIR="/opt/km"
            BIN_DIR="/usr/local/bin"
            SUDO_CMD="sudo"
            ;;
        2)
            INSTALL_MODE="user"
            INSTALL_DIR="$HOME/.local/share/km"
            BIN_DIR="$HOME/.local/bin"
            SUDO_CMD=""
            ;;
        *)
            echo "❌ Invalid choice. Installation cancelled."
            exit 1
            ;;
    esac
fi

# Check Python installation
echo "🐍 Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is required but not found"
    echo "📥 Please install Python 3 using your system package manager:"
    echo "   Ubuntu/Debian: sudo apt install python3 python3-pip"
    echo "   CentOS/RHEL: sudo yum install python3 python3-pip"
    echo "   macOS: brew install python3"
    exit 1
fi

PYTHON_VERSION=$(python3 --version)
echo "✅ Found $PYTHON_VERSION"

# Check pip installation
if ! command -v pip3 &> /dev/null; then
    echo "❌ Error: pip3 is required but not found"
    echo "📥 Please install pip3 using your system package manager"
    exit 1
fi

# Create installation directory
echo "📁 Creating installation directory: $INSTALL_DIR"
$SUDO_CMD mkdir -p "$INSTALL_DIR"
$SUDO_CMD mkdir -p "$BIN_DIR"

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip3 install --user --upgrade pip
pip3 install --user "openai>=1.0.0" "requests>=2.28.0" "httpx[socks]" socksio

# Get current script directory and project root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# Copy program files
echo "📋 Installing program files..."
$SUDO_CMD cp "$PROJECT_ROOT/km.py" "$INSTALL_DIR/"
$SUDO_CMD cp -r "$PROJECT_ROOT/src" "$INSTALL_DIR/"
$SUDO_CMD cp "$PROJECT_ROOT/requirements.txt" "$INSTALL_DIR/"
$SUDO_CMD cp "$PROJECT_ROOT/pyproject.toml" "$INSTALL_DIR/"

# Create system-wide executable
echo "🔧 Creating system executable..."
cat > /tmp/km << 'EOF'
#!/bin/bash
# km launcher script
python3 "INSTALL_DIR_PLACEHOLDER/km.py" "$@"
EOF

# Replace placeholder with actual install directory
sed -i "s|INSTALL_DIR_PLACEHOLDER|$INSTALL_DIR|g" /tmp/km
$SUDO_CMD mv /tmp/km "$BIN_DIR/km"
$SUDO_CMD chmod +x "$BIN_DIR/km"

# Create uninstaller
echo "📝 Creating uninstaller..."
cat > /tmp/uninstall_km.sh << 'EOF'
#!/bin/bash
# km Uninstaller

echo "🗑️  Uninstalling km command line tool..."

# Remove executable
if [ -f "BIN_DIR_PLACEHOLDER/km" ]; then
    SUDO_CMD_PLACEHOLDER rm -f "BIN_DIR_PLACEHOLDER/km"
    echo "✅ Removed executable from BIN_DIR_PLACEHOLDER"
fi

# Remove installation directory
if [ -d "INSTALL_DIR_PLACEHOLDER" ]; then
    SUDO_CMD_PLACEHOLDER rm -rf "INSTALL_DIR_PLACEHOLDER"
    echo "✅ Removed installation directory"
fi

echo "✅ km has been uninstalled successfully."
EOF

# Replace placeholders
sed -i "s|INSTALL_DIR_PLACEHOLDER|$INSTALL_DIR|g" /tmp/uninstall_km.sh
sed -i "s|BIN_DIR_PLACEHOLDER|$BIN_DIR|g" /tmp/uninstall_km.sh
sed -i "s|SUDO_CMD_PLACEHOLDER|$SUDO_CMD|g" /tmp/uninstall_km.sh

$SUDO_CMD mv /tmp/uninstall_km.sh "$INSTALL_DIR/uninstall.sh"
$SUDO_CMD chmod +x "$INSTALL_DIR/uninstall.sh"

# Add to PATH for user installations
if [[ "$INSTALL_MODE" == "user" ]]; then
    # Check if ~/.local/bin is in PATH
    if [[ ":$PATH:" != *":$HOME/.local/bin:"* ]]; then
        echo "🛤️  Adding $HOME/.local/bin to PATH..."
        
        # Determine shell config file
        if [[ -n "$ZSH_VERSION" ]]; then
            SHELL_CONFIG="$HOME/.zshrc"
        elif [[ -n "$BASH_VERSION" ]]; then
            SHELL_CONFIG="$HOME/.bashrc"
        else
            SHELL_CONFIG="$HOME/.profile"
        fi
        
        echo "export PATH=\"\$HOME/.local/bin:\$PATH\"" >> "$SHELL_CONFIG"
        echo "✅ Added to PATH in $SHELL_CONFIG"
        echo "⚠️  Please run 'source $SHELL_CONFIG' or restart your terminal"
    fi
fi

echo
echo "✅ Installation completed successfully!"
echo
echo "📋 Installation Summary:"
echo "   📍 Installed to: $INSTALL_DIR"
echo "   🛤️  Executable: $BIN_DIR/km"
echo "   🔧 Installation mode: $INSTALL_MODE"
echo
echo "🎯 Next Steps:"
echo "   1. Set your API key: export DEEPSEEK_API_KEY='your-api-key'"
if [[ "$INSTALL_MODE" == "user" ]]; then
    echo "   2. Restart your terminal or run: source ~/.bashrc (or ~/.zshrc)"
else
    echo "   2. The 'km' command is now available system-wide"
fi
echo "   3. Run: km --version (to verify installation)"
echo
echo "💡 Usage Examples:"
echo "   km 'list all files in current directory'"
echo "   km '查找所有图片文件'"
echo "   km --lang en_US 'your instruction'"
echo "   km --lang zh_CN '你的指令'"
echo
echo "🗑️  To uninstall: run '$INSTALL_DIR/uninstall.sh'"
echo
