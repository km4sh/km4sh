#!/usr/bin/env python3
"""
km - Cross-platform natural language to shell command tool
"""

import os
import sys

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from km.core import init_client, query_deepseek, analyze_command, check_command_safety, execute_command
from km.i18n import _, init_i18n
from km.personalization import get_personalization_manager

def main():
    """Main function"""
    # Initialize i18n first
    i18n = init_i18n()
    
    if len(sys.argv) < 2:
        print(_("app_name"))
        print(_("usage"))
        examples = _("examples")
        if isinstance(examples, list):
            for example in examples:
                print(f"{_('example_prefix')} {example}")
        sys.exit(1)
    
    # Get user input
    user_instruction = " ".join(sys.argv[1:])
    
    print(_("app_name"))
    print("=" * 50)
    print(f"{_('user_instruction')}: {user_instruction}")
    print()
    
    # Initialize personalization manager
    try:
        personalization_manager = get_personalization_manager()
    except Exception:
        personalization_manager = None
    
    # Initialize client
    client = init_client()
    if not client:
        sys.exit(1)
    
    # Query API for command
    locale = i18n.locale
    command = query_deepseek(client, user_instruction, locale, personalization_manager)
    if not command:
        print(_("no_valid_command"))
        sys.exit(1)
    
    print(f"{_('generated_command')}: {command}")
    
    # Analyze command meaning
    meaning = analyze_command(command)
    print(f"{_('command_meaning')}: {meaning}")
    
    # Safety check
    is_safe, safety_msg = check_command_safety(command)
    print(f"{_('safety_check')}: {safety_msg}")
    
    if not is_safe:
        print(_("dangerous_command_warning"))
        response = input(_("confirm_dangerous_command") + " ")
        if response != "YES":
            print(_("user_cancelled"))
            sys.exit(0)
    
    print()
    # Confirm execution
    response = input(_("confirm_execution") + " ").lower().strip()
    
    if response in ['y', 'yes', '是', '确定']:
        print()
        success = execute_command(command)
        if success:
            print(_("task_completed"))
        else:
            print(_("task_failed"))
            sys.exit(1)
    else:
        print(_("user_cancelled"))
        sys.exit(0)

if __name__ == "__main__":
    main()