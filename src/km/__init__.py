#!/usr/bin/env python3
"""
km4sh - Cross-platform natural language to shell command tool with i18n support

A tool that converts natural language instructions into shell commands
and executes them across different operating systems and shells.
"""

__version__ = "1.3.0"
__author__ = "km4sh Contributors"
__email__ = "contributors@km4sh.dev"
__license__ = "MIT"

# Core exports
from .cli import main
from .core import process_request, init_client, query_api
from .personalization import PersonalizationManager, get_personalization_manager
from .i18n import init_i18n, _, get_current_locale

__all__ = [
    'main',
    'process_request',
    'init_client', 
    'query_api',
    'PersonalizationManager',
    'get_personalization_manager',
    'init_i18n',
    '_',
    'get_current_locale',
]