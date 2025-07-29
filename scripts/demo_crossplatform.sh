#!/bin/bash
# Cross-platform demonstration script for km

echo "🌐 km Cross-Platform Demonstration"
echo "=================================="
echo ""

echo "📋 Platform Information:"
echo "  Current OS: $(uname -s)"
echo "  Shell: $SHELL"
echo "  Python: $(python3 --version 2>/dev/null | cut -d' ' -f2)"
echo ""

echo "🧪 Testing Platform Detection:"
python3 tests/test_platform.py | head -15
echo ""

echo "📝 Example Commands by Platform:"
echo ""

echo "🐧 Linux/macOS Commands:"
echo "  List files: ls -la"
echo "  Find files: find . -name '*.py'"
echo "  Remove files: rm file.txt"
echo "  Copy files: cp source dest"
echo ""

echo "🪟 Windows CMD Commands:"
echo "  List files: dir"
echo "  Find files: dir /s *.py"
echo "  Remove files: del file.txt"
echo "  Copy files: copy source dest"
echo ""

echo "🪟 Windows PowerShell Commands:"
echo "  List files: Get-ChildItem"
echo "  Find files: Get-ChildItem -Recurse -Include *.py"
echo "  Remove files: Remove-Item file.txt"
echo "  Copy files: Copy-Item source dest"
echo ""

echo "🔄 Cross-Platform Command Adaptation Demo:"
echo "  Input: 'ls -la'"
echo "  - Linux/macOS: ls -la"
echo "  - Windows CMD: dir"
echo "  - Windows PS: Get-ChildItem"
echo ""

echo "💡 Usage Examples:"
echo '  km "list all files in current directory"'
echo '  km "列出当前文件夹的所有文件"'
echo '  km --lang en_US "find Python files"'
echo '  km --lang zh_CN "查找Python文件"'
echo ""

echo "✅ Cross-platform support is ready!"
echo "🚀 Try: python3 km.py \"list all files\""
