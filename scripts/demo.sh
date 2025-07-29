#!/bin/bash
# km 功能演示脚本

echo "🚀 km 命令行工具功能演示"
echo "=========================="
echo ""

echo "📋 1. 显示帮助信息："
python3 km.py
echo ""

echo "📋 2. 没有API key时的提示："
python3 km.py "列出当前文件夹所有文件"
echo ""

echo "📋 3. 项目文件结构："
ls -la
echo ""

echo "📋 4. 安装说明："
echo "   - 运行 ./install.sh 安装到系统"
echo "   - 设置环境变量 DEEPSEEK_API_KEY"
echo "   - 使用 km \"中文指令\" 执行命令"
echo ""

echo "📋 5. 示例用法："
echo "   km \"列出当前文件夹所有图片文件\""
echo "   km \"查找包含python的文件\""
echo "   km \"显示最大的5个文件\""
echo "   km \"创建一个名为test的文件夹\""
echo ""

echo "✅ 演示完成! 现在你可以设置API key并开始使用km工具了。"
