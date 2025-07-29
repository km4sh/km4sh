#!/usr/bin/env python3
"""
Core functionality for km command line tool
"""

import os
import subprocess
import re
from typing import Optional, Tuple

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

from .i18n import _

# Configuration
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL = "https://api.deepseek.com"

def get_system_prompt(locale: str = "zh_CN") -> str:
    """Get system prompt based on locale"""
    if locale == "zh_CN":
        return """你是一个Linux shell命令专家。用户会给你中文指令，你需要输出对应的bash命令。

要求：
1. 只输出一行完整的bash命令
2. 如果需要多个命令，用 && 连接
3. 不要添加任何解释、注释或额外文本
4. 如果指令模糊，选择最安全的命令
5. 只输出命令，不要其他内容

例子：
输入：列出当前目录所有图片文件
输出：find . -maxdepth 1 -type f \\( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.gif" -o -iname "*.bmp" -o -iname "*.svg" \\)"""
    else:
        return """You are a Linux shell command expert. Users will give you instructions in natural language, and you need to output the corresponding bash command.

Requirements:
1. Output only one complete bash command line
2. If multiple commands are needed, connect them with &&
3. Do not add any explanations, comments, or extra text
4. If the instruction is ambiguous, choose the safest command
5. Output only the command, nothing else

Example:
Input: list all image files in current directory
Output: find . -maxdepth 1 -type f \\( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.gif" -o -iname "*.bmp" -o -iname "*.svg" \\)"""

def init_client() -> Optional[OpenAI]:
    """Initialize OpenAI client"""
    if OpenAI is None:
        print(_("error") + ": " + _("missing_openai"))
        print(_("install_openai"))
        return None
    
    if not DEEPSEEK_API_KEY:
        print(_("error") + ": " + _("missing_api_key"))
        print(_("api_key_instruction"))
        return None
    
    try:
        client = OpenAI(
            api_key=DEEPSEEK_API_KEY,
            base_url=DEEPSEEK_BASE_URL
        )
        return client
    except Exception as e:
        error_msg = str(e)
        if "socksio" in error_msg or "socks" in error_msg.lower():
            print(_("error") + ": " + _("proxy_config_error"))
            print(_("proxy_solution_1"))
            print(_("proxy_solution_2"))
            print(_("proxy_solution_2_cmd"))
            print(_("proxy_solution_3"))
        else:
            print(_("error") + ": " + _("client_init_failed") + f": {e}")
        return None

def query_deepseek(client: OpenAI, user_instruction: str, locale: str = "zh_CN") -> Optional[str]:
    """Query DeepSeek API for command"""
    print(_("searching"))
    
    try:
        system_prompt = get_system_prompt(locale)
        
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_instruction}
            ],
            "temperature": 0.1,
            "max_tokens": 200
        }
        
        response = client.chat.completions.create(**payload)
        
        if response.choices and response.choices[0].message:
            command = response.choices[0].message.content.strip()
            print(_("command_received"))
            return command
        else:
            print(_("error") + ": " + _("api_response_error"))
            return None
            
    except Exception as e:
        print(_("error") + ": " + _("api_request_failed") + f": {e}")
        return None

def analyze_command(command: str) -> str:
    """Analyze command meaning"""
    if not command:
        return _("cannot_analyze")
    
    # Command analysis patterns
    analysis_map = {
        r'find.*-type f': _("analysis_find_files"),
        r'find.*-type d': _("analysis_find_dirs"),
        r'ls.*-l': _("analysis_list_detailed"),
        r'^ls': _("analysis_list_files"),
        r'rm.*-rf': _("analysis_delete_recursive"),
        r'^rm': _("analysis_delete_files"),
        r'mv\s': _("analysis_move_rename"),
        r'cp.*-r': _("analysis_copy_recursive"),
        r'^cp': _("analysis_copy_files"),
        r'grep': _("analysis_search_text"),
        r'tar.*-z': _("analysis_compress"),
        r'zip|unzip': _("analysis_zip"),
        r'chmod': _("analysis_chmod"),
        r'chown': _("analysis_chown"),
        r'mkdir': _("analysis_mkdir"),
        r'cat|less|more': _("analysis_view_file"),
        r'head|tail': _("analysis_view_partial"),
        r'sort': _("analysis_sort"),
        r'wc': _("analysis_statistics"),
        r'du.*-h': _("analysis_disk_usage"),
        r'ps.*aux': _("analysis_processes_all"),
        r'^ps': _("analysis_processes"),
        r'kill': _("analysis_kill_process"),
        r'wget|curl': _("analysis_download"),
    }
    
    for pattern, meaning in analysis_map.items():
        if re.search(pattern, command, re.IGNORECASE):
            return meaning
    
    return _("analysis_execute")

def check_command_safety(command: str) -> Tuple[bool, str]:
    """Check command safety"""
    if not command:
        return False, _("empty_command")
    
    # Dangerous command patterns
    dangerous_patterns = [
        (r'rm.*-rf.*/', _("warning_rm_root")),
        (r'rm.*-rf.*\*', _("warning_rm_all")),
        (r'dd.*if=.*of=/dev/', _("warning_dd_device")),
        (r'mkfs|fdisk', _("warning_format_disk")),
        (r'>\s*/dev/null.*2>&1.*&', _("warning_background_process")),
        (r'curl.*\|.*sh', _("warning_download_execute")),
        (r'wget.*\|.*sh', _("warning_download_execute")),
    ]
    
    for pattern, warning in dangerous_patterns:
        if re.search(pattern, command, re.IGNORECASE):
            return False, warning
    
    return True, _("safe_command")

def execute_command(command: str) -> bool:
    """Execute command"""
    try:
        print(f"{_('executing_command')}: {command}")
        print("-" * 50)
        
        result = subprocess.run(
            command, 
            shell=True, 
            capture_output=False,
            text=True
        )
        
        print("-" * 50)
        if result.returncode == 0:
            print(_("command_success"))
            return True
        else:
            print(_("command_failed") + f" ({_('error')}: {result.returncode})")
            return False
            
    except KeyboardInterrupt:
        print(f"\n{_('user_interrupted')}")
        return False
    except Exception as e:
        print(_("error") + ": " + _("execution_error") + f": {e}")
        return False
