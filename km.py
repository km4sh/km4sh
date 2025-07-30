#!/usr/bin/env python3
"""
km - 中文命令行工具
将中文自然语言转换为 shell 命令并执行
"""

import os
import sys
import json
import subprocess
import re
import platform
from typing import Optional
try:
    from openai import OpenAI
except ImportError:
    print("❌ 错误: 请先安装 openai 库")
    print("🔧 运行: pip install openai>=1.0.0")
    sys.exit(1)

# Windows console encoding fix
if platform.system().lower() == 'windows':
    import codecs
    import io
    
    # Set stdout/stderr to UTF-8 encoding for Windows
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    else:
        # Fallback for older Python versions
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 配置
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL = "https://api.deepseek.com"

# 系统提示词
SYSTEM_PROMPT = """你是一个Linux shell命令专家。用户会给你中文指令，你需要输出对应的bash命令。

要求：
1. 只输出一行完整的bash命令
2. 如果需要多个命令，用 && 连接
3. 不要添加任何解释、注释或额外文本
4. 如果指令模糊，选择最安全的命令
5. 只输出命令，不要其他内容

例子：
输入：列出当前目录所有图片文件
输出：find . -maxdepth 1 -type f \\( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.gif" -o -iname "*.bmp" -o -iname "*.svg" \\)
"""

def init_client() -> Optional[OpenAI]:
    """初始化 OpenAI 客户端"""
    if not DEEPSEEK_API_KEY:
        print("❌ 错误: 请设置 DEEPSEEK_API_KEY 环境变量")
        print("🔧 在 ~/.zshrc 中添加: export DEEPSEEK_API_KEY='your-api-key'")
        return None
    
    try:
        client = OpenAI(
            api_key=DEEPSEEK_API_KEY,
            base_url=DEEPSEEK_BASE_URL
        )
        return client
    except Exception as e:
        error_msg = str(e)
        if "socksio" in error_msg:
            print("❌ 网络代理配置问题")
            print("🔧 如果使用SOCKS代理，请安装: pip install httpx[socks]")
            print("🔧 或者临时关闭代理进行测试")
        else:
            print(f"❌ 初始化客户端失败: {e}")
        return None

def query_deepseek(client: OpenAI, user_instruction: str) -> Optional[str]:
    """查询 DeepSeek API 获取命令"""
    print("🔍 正在发送请求……")
    
    try:
        # 构建 payload
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_instruction}
            ],
            "temperature": 0.1,
            "max_tokens": 200
        }
        
        response = client.chat.completions.create(**payload)
        
        if response.choices and response.choices[0].message:
            command = response.choices[0].message.content.strip()
            print("✅ 获取到命令")
            return command
        else:
            print("❌ API响应异常")
            return None
            
    except Exception as e:
        print(f"❌ API请求失败: {e}")
        return None

def analyze_command(command: str) -> str:
    """分析命令含义"""
    if not command:
        return "❓ 无法分析空命令"
    
    # 简单的命令分析
    analysis_map = {
        r'find.*-type f': "🔍 查找文件",
        r'find.*-type d': "🔍 查找文件夹", 
        r'ls.*-l': "📋 详细列出文件",
        r'^ls': "📋 列出文件",
        r'rm.*-rf': "🗑️  递归删除文件/文件夹",
        r'^rm': "🗑️  删除文件",
        r'mv\s': "📦 移动/重命名文件",
        r'cp.*-r': "📋 递归复制文件夹",
        r'^cp': "📋 复制文件",
        r'grep': "🔍 搜索文本内容",
        r'tar.*-z': "📦 压缩/解压文件",
        r'zip|unzip': "📦 ZIP压缩/解压",
        r'chmod': "🔐 修改文件权限",
        r'chown': "👤 修改文件所有者",
        r'mkdir': "📁 创建文件夹",
        r'cat|less|more': "📖 查看文件内容",
        r'head|tail': "📖 查看文件头尾",
        r'sort': "🔄 排序",
        r'wc': "📊 统计信息",
        r'du.*-h': "📊 查看磁盘使用情况",
        r'ps.*aux': "🖥️  查看所有进程",
        r'^ps': "🖥️  查看进程",
        r'kill': "❌ 终止进程",
        r'wget|curl': "⬇️  下载文件",
    }
    
    for pattern, meaning in analysis_map.items():
        if re.search(pattern, command, re.IGNORECASE):
            return meaning
    
    return "🔧 执行命令"

def check_command_safety(command: str) -> tuple[bool, str]:
    """检查命令安全性"""
    if not command:
        return False, "❌ 空命令"
    
    # 危险命令检查
    dangerous_patterns = [
        (r'rm.*-rf.*/', "⚠️  递归删除根目录或重要目录"),
        (r'rm.*-rf.*\*', "⚠️  递归删除所有文件"),
        (r'dd.*if=.*of=/dev/', "⚠️  直接写入设备文件"),
        (r'mkfs|fdisk', "⚠️  格式化磁盘操作"),
        (r'>\s*/dev/null.*2>&1.*&', "⚠️  后台运行可能的恶意进程"),
        (r'curl.*\|.*sh', "⚠️  下载并执行未知脚本"),
        (r'wget.*\|.*sh', "⚠️  下载并执行未知脚本"),
    ]
    
    for pattern, warning in dangerous_patterns:
        if re.search(pattern, command, re.IGNORECASE):
            return False, warning
    
    return True, "✅ 命令看起来安全"

def execute_command(command: str) -> bool:
    """执行命令"""
    try:
        print(f"🚀 执行命令: {command}")
        print("-" * 50)
        
        result = subprocess.run(
            command, 
            shell=True, 
            capture_output=False,
            text=True
        )
        
        print("-" * 50)
        if result.returncode == 0:
            print("✅ 命令执行成功")
            return True
        else:
            print(f"❌ 命令执行失败 (退出码: {result.returncode})")
            return False
            
    except KeyboardInterrupt:
        print("\n⚠️  用户中断执行")
        return False
    except Exception as e:
        print(f"❌ 执行出错: {e}")
        return False

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("🤖 km - 中文命令行工具")
        print("📖 用法: km \"你的中文指令\"")
        print("📖 示例: km \"列出当前文件夹所有图片文件\"")
        print("📖 示例: km \"查找包含python的文件\"")
        sys.exit(1)
    
    # 处理特殊参数
    if sys.argv[1] == '--version':
        print("🤖 km - 中文命令行工具")
        print("版本: 1.2.0")
        print("作者: km Contributors")
        sys.exit(0)
    
    if sys.argv[1] == '--help':
        print("🤖 km - 中文命令行工具")
        print("📖 用法: km \"你的中文指令\"")
        print("📖 示例: km \"列出当前文件夹所有图片文件\"")
        print("📖 示例: km \"查找包含python的文件\"")
        print("")
        print("特殊参数:")
        print("  --version        显示版本信息")
        print("  --help           显示帮助信息")
        sys.exit(0)
    
    # 获取用户输入
    user_instruction = " ".join(sys.argv[1:])
    
    print("🤖 km - 中文命令行工具")
    print("=" * 50)
    print(f"📝 用户指令: {user_instruction}")
    print()
    
    # 初始化客户端
    client = init_client()
    if not client:
        sys.exit(1)
    
    # 查询API获取命令
    command = query_deepseek(client, user_instruction)
    if not command:
        print("❌ 未能获取到有效命令")
        sys.exit(1)
    
    print(f"💻 生成命令: {command}")
    
    # 分析命令含义
    meaning = analyze_command(command)
    print(f"📋 命令含义: {meaning}")
    
    # 安全检查
    is_safe, safety_msg = check_command_safety(command)
    print(f"🔒 安全检查: {safety_msg}")
    
    if not is_safe:
        print("⚠️  检测到潜在危险命令，建议手动检查后执行")
        response = input("🤔 仍要执行吗? (输入 'YES' 确认): ")
        if response != "YES":
            print("❌ 用户取消执行")
            sys.exit(0)
    
    print()
    # 确认执行
    response = input("❓ 是否执行此命令? (y/N): ").lower().strip()
    
    if response in ['y', 'yes']:
        print()
        success = execute_command(command)
        if success:
            print("🎉 任务完成!")
        else:
            print("😞 任务执行失败")
            sys.exit(1)
    else:
        print("❌ 用户取消执行")
        sys.exit(0)

if __name__ == "__main__":
    main()