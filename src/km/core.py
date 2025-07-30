#!/usr/bin/env python3
"""
Core functionality for km command line tool
"""

import os
import subprocess
import re
import time
import sys
from typing import Optional, Tuple, Dict, Any
from enum import Enum

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

from .i18n import _
from .platform import get_platform

class APIProvider(Enum):
    """Supported API providers"""
    DEEPSEEK = "deepseek"
    VOLCENGINE = "volcengine"

# API Configuration
API_CONFIGS = {
    APIProvider.DEEPSEEK: {
        "base_url": "https://api.deepseek.com",
        "model": "deepseek-chat",
        "api_key_env": ["API_KEY", "DEEPSEEK_API_KEY"],  # Multiple env var options
    },
    APIProvider.VOLCENGINE: {
        "base_url": "https://ark.cn-beijing.volces.com/api/v3",
        "model": "doubao-seed-1-6-flash-250715",
        "api_key_env": ["ARK_API_KEY", "API_KEY"],  # Volcengine prefers ARK_API_KEY
    }
}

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

def get_api_provider() -> APIProvider:
    """Determine which API provider to use based on config file or environment"""
    # First check personalization config
    try:
        from .personalization import PersonalizationManager
        pm = PersonalizationManager()
        provider_name = pm.get_api_provider()
        
        # Only use config provider if it has a valid API key
        if pm.has_valid_api_key(provider_name):
            return APIProvider(provider_name)
    except ImportError:
        pass
    
    # Fallback to environment variables
    # Check for Volcengine API key first (more specific)
    if os.getenv("ARK_API_KEY"):
        return APIProvider.VOLCENGINE
    
    # Check for generic or DeepSeek API key
    if os.getenv("API_KEY") or os.getenv("DEEPSEEK_API_KEY"):
        return APIProvider.DEEPSEEK
    
    # Default to DeepSeek for backward compatibility
    return APIProvider.DEEPSEEK

def get_api_key_for_provider(provider: APIProvider) -> Optional[str]:
    """Get API key for the specified provider"""
    config = API_CONFIGS[provider]
    for env_var in config["api_key_env"]:
        api_key = os.getenv(env_var)
        if api_key:
            return api_key
    return None

def check_and_get_api_key() -> Tuple[Optional[str], APIProvider]:
    """Check for API key and determine provider. Returns (api_key, provider)"""
    # Determine the best available provider
    provider = get_api_provider()
    
    # First check personalization config
    try:
        from .personalization import PersonalizationManager
        pm = PersonalizationManager()
        
        # If we have a configured provider with valid key, use it
        if pm.has_valid_api_key(provider.value):
            api_key = pm.get_api_key(provider.value)
            return api_key, provider
        
        # Otherwise check if any other provider has a key
        for other_provider in ['deepseek', 'volcengine']:
            if pm.has_valid_api_key(other_provider):
                pm.set_api_provider(other_provider)  # Update current provider
                api_key = pm.get_api_key(other_provider)
                return api_key, APIProvider(other_provider)
                
    except ImportError:
        pass
    
    # Fallback to environment variables
    api_key = get_api_key_for_provider(provider)
    if api_key:
        return api_key, provider
    
    # If still not found, prompt user for first-time setup
    try:
        from .config_manager import check_and_prompt_api_key
        from .personalization import PersonalizationManager
        pm = PersonalizationManager()
        api_key = check_and_prompt_api_key(pm)
        if api_key:
            # Return the key with the current provider (which was set in the prompt function)
            current_provider = APIProvider(pm.get_api_provider())
            return api_key, current_provider
    except ImportError:
        pass
    
    return None, provider
    
    return api_key, provider

def init_client():
    """Initialize OpenAI client with proxy-aware configuration"""
    if OpenAI is None:
        print(_("error") + ": " + _("missing_openai"))
        print(_("install_openai"))
        return None, None
    
    # Get API key and provider with user prompt if needed
    api_key, provider = check_and_get_api_key()
    if not api_key:
        print(_("error") + ": " + _("missing_api_key"))
        print(_("api_key_instruction"))
        return None, None
    
    # Get provider configuration
    try:
        from .personalization import PersonalizationManager
        pm = PersonalizationManager()
        base_url = pm.get_api_base_url(provider.value)
        model = pm.get_api_model(provider.value)
    except ImportError:
        # Fallback to hardcoded config
        config = API_CONFIGS[provider]
        base_url = config["base_url"]
        model = config["model"]
    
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
            base_url=base_url
        )
        return client, provider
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
        return None, None

def init_client_for_test(api_key: str, base_url: str):
    """Initialize OpenAI client with specified parameters for testing"""
    if OpenAI is None:
        return None
    
    try:
        client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        return client
    except Exception as e:
        print(_("error") + ": " + _("client_init_failed") + f": {e}")
        return None

def query_api(client, provider: APIProvider, user_instruction: str, locale: str = "zh_CN", personalization_manager=None):
    """Query API for command (supports multiple providers)"""
    # Show API provider info
    provider_name = "DeepSeek" if provider == APIProvider.DEEPSEEK else "Volcengine/Doubao"
    print(f"{_('searching')} ({_('using_api').format(provider=provider_name)})")
    
    # Record start time
    start_time = time.time()
    
    try:
        # Get base system prompt first
        base_system_prompt = get_system_prompt(locale)
        
        # Use personalized system prompt if available
        if personalization_manager:
            system_prompt = personalization_manager.get_personalized_system_prompt(base_system_prompt, locale)
        else:
            system_prompt = base_system_prompt
        
        # Get model for this provider
        config = API_CONFIGS[provider]
        model = config["model"]
        
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_instruction}
            ],
            "temperature": 0.1,
            "max_tokens": 500  # Increased for personalized responses
        }
        
        response = client.chat.completions.create(**payload)
        
        # Calculate response time
        response_time = time.time() - start_time
        
        if response.choices and response.choices[0].message:
            command = response.choices[0].message.content.strip()
            print(f"{_('command_received')} ({_('response_time').format(time=response_time)})")
            return command
        else:
            print(_("error") + ": " + _("api_response_error"))
            return None
            
    except Exception as e:
        response_time = time.time() - start_time
        print(f"{_('error')}: {_('api_request_failed')}: {e} ({_('response_time').format(time=response_time)})")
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

def add_to_shell_history(command: str):
    """Add command to shell history"""
    try:
        platform = get_platform()
        shell_type = platform.shell_type
        
        # Get user's home directory
        home = os.path.expanduser("~")
        
        if shell_type == "bash":
            history_file = os.path.join(home, ".bash_history")
        elif shell_type == "zsh":
            history_file = os.path.join(home, ".zsh_history")
        elif shell_type == "fish":
            history_file = os.path.join(home, ".local/share/fish/fish_history")
        elif shell_type in ["cmd", "powershell"]:
            # Windows doesn't have persistent history files in the same way
            return
        else:
            # Try bash history as fallback
            history_file = os.path.join(home, ".bash_history")
        
        # Append command to history file
        if os.path.exists(os.path.dirname(history_file)) or shell_type in ["bash", "zsh"]:
            with open(history_file, "a", encoding="utf-8") as f:
                if shell_type == "zsh":
                    # Zsh history format: : timestamp:duration;command
                    timestamp = int(time.time())
                    f.write(f": {timestamp}:0;{command}\n")
                elif shell_type == "fish":
                    # Fish history format is more complex, simplified here
                    timestamp = int(time.time())
                    f.write(f"- cmd: {command}\n  when: {timestamp}\n")
                else:
                    # Bash format
                    f.write(f"{command}\n")
                    
    except Exception as e:
        # Silently ignore history errors to not interrupt command execution
        pass


def execute_command(command: str) -> bool:
    """Execute command using platform-appropriate method"""
    try:
        platform = get_platform()
        
        # Display command prominently
        print("\n" + "="*60)
        print(f"{_('executing_command')}:")
        print(f"📋 {command}")
        print("="*60)
        
        # Add to shell history before execution
        add_to_shell_history(command)
        
        # Use platform-aware execution
        result = platform.execute_command(command, capture_output=False)
        
        print("="*60)
        if result.returncode == 0:
            print(_("command_success"))
            return True
        else:
            print(f"{_('command_failed')} ({_('error')}: {result.returncode})")
            return False
            
    except KeyboardInterrupt:
        print(f"\n{_('user_interrupted')}")
        return False
    except Exception as e:
        print(f"{_('error')}: {_('execution_error')}: {e}")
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
        
        # Initialize client and get provider
        client, provider = init_client()
        if not client:
            return False
            
        # Initialize personalization manager
        pm = PersonalizationManager()
        
        # Query for command using the determined provider
        command = query_api(client, provider, query, locale, pm)
        if not command:
            return False
            
        # Display generated command prominently
        print("\n" + "🎯" + "="*58 + "🎯")
        print(f"{_('generated_command')}:")
        print(f"📝 {command}")
        print("🎯" + "="*58 + "🎯")
        
        # Analyze and display command
        meaning = analyze_command(command)
        print(f"{_('command_meaning')}: {meaning}")
        
        # Check safety
        is_safe, warning = check_command_safety(command)
        print(f"{_('safety_check')}: {warning}")
        
        if not is_safe:
            print(f"🚨 {_('dangerous_command_warning')}")
            response = input(f"{_('confirm_dangerous_command')} ")
            if response.upper() != "YES":
                print(_("user_cancelled"))
                return False
        
        # Check if auto-confirm is enabled for safe commands
        auto_confirm_safe = pm.config.get('user_preferences', {}).get('auto_confirm_safe', False)
        
        if is_safe and auto_confirm_safe:
            print(f"\n{_('auto_executing_safe_command')}")
        else:
            # Ask for execution confirmation
            print()
            response = input(f"{_('confirm_execution')} ").lower().strip()
            
            if response not in ['y', 'yes', '是', '确定']:
                print(_("user_cancelled"))
                return False
        
        # Execute command
        success = execute_command(command)
        
        if success:
            print(f"\n{_('task_completed')}")
        else:
            print(f"\n{_('task_failed')}")
            
        return success
        
    except KeyboardInterrupt:
        print(f"\n{_('user_interrupted')}")
        return False
    except Exception as e:
        print(f"{_('error')}: {str(e)}")
        return False
