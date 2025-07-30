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
from .platform import get_platform

# Configuration
API_KEY = os.getenv("API_KEY") or os.getenv("DEEPSEEK_API_KEY")  # Backward compatibility
DEEPSEEK_BASE_URL = "https://api.deepseek.com"

def get_system_prompt(locale: str = "zh_CN") -> str:
    """Get system prompt based on locale, platform, and personalization"""
    platform = get_platform()
    
    # Import personalization manager here to avoid circular imports
    try:
        from .personalization import get_personalization_manager
        personalization_manager = get_personalization_manager()
    except ImportError:
        personalization_manager = None
    
    # Get platform-specific information
    system_info = f"Operating System: {platform.system.title()}"
    shell_info = f"Shell: {platform.shell_type}"
    
    if locale == "zh_CN":
        base_prompt = f"""你是一个跨平台shell命令专家。用户会给你中文指令，你需要输出对应的shell命令。

系统信息：
- {system_info}
- {shell_info}

要求：
1. 只输出一行完整的shell命令
2. 如果需要多个命令，用适当的连接符连接（Windows用 & 或 &&，Unix用 &&）
3. 不要添加任何解释、注释或额外文本
4. 根据当前操作系统生成对应的命令：
   - Windows CMD: 使用 dir, del, copy, move 等命令
   - Windows PowerShell: 使用 Get-ChildItem, Remove-Item, Copy-Item 等命令
   - Linux/macOS: 使用 ls, rm, cp, mv 等命令
5. 如果指令模糊，选择最安全的命令
6. 只输出命令，不要其他内容

例子：
输入：列出当前目录所有图片文件
Windows CMD输出：dir *.jpg *.jpeg *.png *.gif *.bmp
Windows PS输出：Get-ChildItem -Include *.jpg,*.jpeg,*.png,*.gif,*.bmp
Linux/macOS输出：find . -maxdepth 1 -type f \\( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.gif" -o -iname "*.bmp" \\)"""
    else:
        base_prompt = f"""You are a cross-platform shell command expert. Users will give you instructions in natural language, and you need to output the corresponding shell command.

System Information:
- {system_info}
- {shell_info}

Requirements:
1. Output only one complete shell command line
2. If multiple commands are needed, connect them with appropriate connectors (Windows: & or &&, Unix: &&)
3. Do not add any explanations, comments, or extra text
4. Generate commands based on the current operating system:
   - Windows CMD: Use dir, del, copy, move commands
   - Windows PowerShell: Use Get-ChildItem, Remove-Item, Copy-Item commands
   - Linux/macOS: Use ls, rm, cp, mv commands
5. If the instruction is ambiguous, choose the safest command
6. Output only the command, nothing else

Example:
Input: list all image files in current directory
Windows CMD Output: dir *.jpg *.jpeg *.png *.gif *.bmp
Windows PS Output: Get-ChildItem -Include *.jpg,*.jpeg,*.png,*.gif,*.bmp
Linux/macOS Output: find . -maxdepth 1 -type f \\( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.gif" -o -iname "*.bmp" \\)"""
    
    # Apply personalization if available
    if personalization_manager:
        base_prompt = personalization_manager.get_personalized_system_prompt(base_prompt, locale)
        print(_("personalized_prompt_applied"))
    
    return base_prompt

def check_and_get_api_key() -> Optional[str]:
    """Check for API key and prompt user if not found"""
    # First check environment variables
    api_key = API_KEY
    if api_key:
        return api_key
    
    # If not found, check personalization config
    try:
        from .personalization import get_personalization_manager
        personalization_manager = get_personalization_manager()
        stored_key = personalization_manager.get_api_key()
        if stored_key:
            return stored_key
    except ImportError:
        pass
    
    # If still not found, prompt user for first-time setup
    print(_("api_key_required"))
    api_key = input(_("api_key_prompt")).strip()
    
    if not api_key:
        return None
    
    # Save to personalization config
    try:
        from .personalization import get_personalization_manager
        personalization_manager = get_personalization_manager()
        if personalization_manager.save_api_key(api_key):
            print(_("api_key_saved"))
        else:
            print(_("api_key_save_failed"))
    except ImportError:
        print(_("api_key_save_failed"))
    
    return api_key

def init_client():
    """Initialize OpenAI client with proxy-aware configuration"""
    if OpenAI is None:
        print(_("error") + ": " + _("missing_openai"))
        print(_("install_openai"))
        return None
    
    # Get API key with user prompt if needed
    api_key = check_and_get_api_key()
    if not api_key:
        print(_("error") + ": " + _("missing_api_key"))
        print(_("api_key_instruction"))
        return None
    
    # Import proxy manager here to avoid circular imports
    try:
        from .proxy import get_proxy_manager
        proxy_manager = get_proxy_manager()
        
        # Only test connectivity on first run, not every time
        if not hasattr(init_client, '_proxy_tested'):
            print(_("proxy_auto_detection"))
            use_proxy, recommendation, suggestions = proxy_manager.get_proxy_recommendation()
            
            if recommendation != 'both_working' and suggestions:
                print(f"💡 {_('network_recommendation')}:")
                for suggestion in suggestions:
                    print(f"  • {suggestion}")
                print()
            
            init_client._proxy_tested = True
        
    except ImportError:
        # Fallback if proxy module not available
        pass
    
    try:
        client = OpenAI(
            api_key=api_key,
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

def query_deepseek(client, user_instruction: str, locale: str = "zh_CN", personalization_manager=None):
    """Query DeepSeek API for command"""
    print(_("searching"))
    
    try:
        # Get base system prompt first
        base_system_prompt = get_system_prompt(locale)
        
        # Use personalized system prompt if available
        if personalization_manager:
            system_prompt = personalization_manager.get_personalized_system_prompt(base_system_prompt, locale)
        else:
            system_prompt = base_system_prompt
        
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_instruction}
            ],
            "temperature": 0.1,
            "max_tokens": 500  # Increased for personalized responses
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
    """Check command safety with platform-specific patterns"""
    if not command:
        return False, _("empty_command")
    
    platform = get_platform()
    dangerous_patterns = platform.get_dangerous_patterns()
    
    # Check against dangerous patterns
    for pattern in dangerous_patterns:
        if re.search(pattern, command, re.IGNORECASE):
            # Get appropriate warning message based on pattern
            if 'rm.*-rf.*/' in pattern or 'format.*[c-z]:' in pattern:
                return False, _("warning_rm_root")
            elif 'rm.*-rf.*\\*' in pattern or 'del.*/.*\\*' in pattern:
                return False, _("warning_rm_all")
            elif 'dd.*if=.*of=/dev/' in pattern:
                return False, _("warning_dd_device")
            elif 'mkfs|fdisk' in pattern:
                return False, _("warning_format_disk")
            elif 'curl.*\\|.*sh' in pattern or 'wget.*\\|.*sh' in pattern:
                return False, _("warning_download_execute")
            else:
                return False, _("dangerous_command")
    
    return True, _("safe_command")

def execute_command(command: str) -> bool:
    """Execute command using platform-appropriate method"""
    try:
        platform = get_platform()
        
        print(f"{_('executing_command')}: {command}")
        print("-" * 50)
        
        # Use platform-aware execution
        result = platform.execute_command(command, capture_output=False)
        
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


def process_request(query: str) -> bool:
    """
    Process a natural language request and execute the corresponding command.
    
    Args:
        query: Natural language instruction
        
    Returns:
        True if successful, False otherwise
    """
    from .i18n import get_current_locale, _
    from .personalization import PersonalizationManager
    
    try:
        # Get current locale
        locale = get_current_locale()
        
        # Initialize client
        client = init_client()
        if not client:
            return False
            
        # Initialize personalization manager
        pm = PersonalizationManager()
        
        # Query for command
        result = query_deepseek(client, query, locale, pm)
        if not result:
            return False
            
        # Extract command from result
        command = result.get('command', '')
        if not command:
            print(_("no_valid_command"))
            return False
            
        # Analyze and display command
        print(analyze_command(command))
        
        # Check safety
        is_safe, warning = check_command_safety(command)
        if not is_safe:
            print(f"{_('safety_warning')}: {warning}")
            return False
            
        # Execute command
        return execute_command(command)
        
    except Exception as e:
        print(f"{_('error')}: {str(e)}")
        return False
