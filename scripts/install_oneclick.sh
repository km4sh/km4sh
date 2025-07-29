#!/bin/bash
# km one-click installation script for Unix-like systems

set -e  # Exit on any error

echo "🚀 km One-Click Installation Script"
echo "=================================="
echo ""

# Color definitions for better output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Check if running as root
if [ "$EUID" -eq 0 ]; then
    print_warning "Running as root detected. This script will install for system-wide access."
    INSTALL_BASE="/usr/local/lib"
    BIN_DIR="/usr/local/bin"
    GLOBAL_INSTALL=true
else
    print_info "Running as regular user. Installing to user directory."
    INSTALL_BASE="$HOME/.local/lib"
    BIN_DIR="$HOME/.local/bin"
    GLOBAL_INSTALL=false
fi

KM_DIR="$INSTALL_BASE/km"

# Check Python installation
print_info "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    print_error "Python 3 is required but not installed."
    echo "Please install Python 3 and try again:"
    echo "  Ubuntu/Debian: sudo apt install python3 python3-pip"
    echo "  CentOS/RHEL: sudo yum install python3 python3-pip"
    echo "  macOS: brew install python3"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
print_status "Python $PYTHON_VERSION found"

# Check pip installation
if ! command -v pip3 &> /dev/null && ! command -v pip &> /dev/null; then
    print_error "pip is required but not installed."
    echo "Please install pip and try again:"
    echo "  Ubuntu/Debian: sudo apt install python3-pip"
    echo "  CentOS/RHEL: sudo yum install python3-pip"
    exit 1
fi

# Get the directory containing this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# Install Python dependencies  
print_info "Installing Python dependencies..."
if [ -f "$PROJECT_ROOT/requirements.txt" ]; then
    pip3 install --user openai>=1.0.0 requests>=2.28.0 httpx[socks] socksio
    print_status "Dependencies installed"
else
    print_warning "requirements.txt not found, installing core dependencies only"
    pip3 install --user openai>=1.0.0 requests>=2.28.0
fi

# Create installation directories
print_info "Creating installation directories..."
mkdir -p "$INSTALL_BASE"
mkdir -p "$BIN_DIR"

# Remove existing installation
if [ -d "$KM_DIR" ]; then
    print_info "Removing existing km installation..."
    rm -rf "$KM_DIR"
fi

# Copy km project to installation directory
print_info "Copying km project files..."
mkdir -p "$KM_DIR"
cp -r "$PROJECT_ROOT/src" "$KM_DIR/"
cp "$PROJECT_ROOT/km.py" "$KM_DIR/"

# Create the main executable script
print_info "Creating km executable..."
cat > "$BIN_DIR/km" << EOF
#!/bin/bash
# km - Natural Language Command Tool
# Installed version

# Run km with Python
exec python3 "$KM_DIR/km.py" "\$@"
EOF

# Make executable
chmod +x "$BIN_DIR/km"

# Check if installation directory is in PATH
if [[ ":$PATH:" != *":$BIN_DIR:"* ]]; then
    print_warning "$BIN_DIR is not in your PATH"
    
    # Determine shell configuration file
    if [ -n "$ZSH_VERSION" ]; then
        SHELL_CONFIG="$HOME/.zshrc"
    elif [ -n "$BASH_VERSION" ]; then
        SHELL_CONFIG="$HOME/.bashrc"
    else
        SHELL_CONFIG="$HOME/.profile"
    fi
    
    echo ""
    print_info "To use km from anywhere, add this line to your $SHELL_CONFIG:"
    echo "export PATH=\"\$PATH:$BIN_DIR\""
    echo ""
    print_info "Or run this command now:"
    echo "echo 'export PATH=\"\$PATH:$BIN_DIR\"' >> $SHELL_CONFIG"
    echo "source $SHELL_CONFIG"
fi

echo ""
print_info "Setup your API key by adding to your shell configuration:"
echo "export DEEPSEEK_API_KEY='your-api-key-here'"
echo ""

# Installation complete
print_status "Installation completed successfully!"
echo ""
echo "📋 Next steps:"
echo "1. Set your API key: export DEEPSEEK_API_KEY='your-key'"
echo "2. Add $BIN_DIR to PATH if needed"
echo "3. Run: km --version"
echo ""

# Test installation
print_info "Testing installation..."
if [ -x "$BIN_DIR/km" ]; then
    print_status "km is executable"
    if [[ ":$PATH:" == *":$BIN_DIR:"* ]]; then
        print_status "Installation test successful - try: km --version"
    else
        print_status "Installation successful - use: $BIN_DIR/km --version"
    fi
else
    print_error "Installation may have failed - km is not executable"
    exit 1
fi
