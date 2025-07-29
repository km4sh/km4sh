#!/usr/bin/env python3
"""
km - Natural Language Command Line Tool

A tool that converts natural language instructions to shell commands and executes them.
Supports both Chinese and English interfaces with cross-platform compatibility.
Works on Windows (CMD/PowerShell), Linux, and macOS.
"""

__version__ = "1.2.0"
__author__ = "km development team"

from .core import (
    init_client,
    query_deepseek,
    analyze_command,
    check_command_safety,
    execute_command
)

from .i18n import init_i18n, get_i18n, _

from .platform import get_platform, init_platform

from .privileges import get_privilege_manager, init_privilege_manager

from .proxy import get_proxy_manager, init_proxy_manager

from .personalization import get_personalization_manager, init_personalization_manager

__all__ = [
    'init_client',
    'query_deepseek', 
    'analyze_command',
    'check_command_safety',
    'execute_command',
    'init_i18n',
    'get_i18n',
    '_',
    'get_platform',
    'init_platform',
    'get_privilege_manager',
    'init_privilege_manager',
    'get_proxy_manager',
    'init_proxy_manager',
    'get_personalization_manager',
    'init_personalization_manager'
]
