#!/bin/bash
# 代理环境修复脚本

echo "🔧 km 代理问题修复脚本"
echo "=" * 40

echo "📋 当前代理设置："
env | grep -i proxy || echo "  无代理设置"

echo ""
echo "🎯 选择解决方案："
echo "1. 安装SOCKS代理支持（推荐）"
echo "2. 创建无代理环境的km别名"
echo "3. 显示手动配置说明"

read -p "请选择 (1-3): " choice

case $choice in
    1)
        echo "📦 安装代理支持包..."
        pip install httpx[socks] socksio
        echo "✅ 安装完成，现在可以使用 km 命令了"
        ;;
    2)
        echo "📝 创建无代理别名..."
        echo 'alias km-noproxy="unset http_proxy https_proxy all_proxy && km"' >> ~/.zshrc
        echo "✅ 已添加 km-noproxy 别名到 ~/.zshrc"
        echo "🔧 使用 source ~/.zshrc 重新加载配置"
        echo "🚀 然后使用 km-noproxy \"你的指令\" 来运行"
        ;;
    3)
        echo "📖 手动配置说明："
        echo ""
        echo "方案A - 临时关闭代理："
        echo "  unset http_proxy https_proxy all_proxy"
        echo "  km \"你的指令\""
        echo ""
        echo "方案B - 在 ~/.zshrc 中添加函数："
        echo "  km_noproxy() {"
        echo "    (unset http_proxy https_proxy all_proxy; km \"\$@\")"
        echo "  }"
        echo ""
        echo "方案C - 安装依赖包："
        echo "  pip install httpx[socks] socksio"
        ;;
    *)
        echo "❌ 无效选择"
        exit 1
        ;;
esac

echo ""
echo "🎉 修复完成！"
