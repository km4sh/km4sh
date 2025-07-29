#!/usr/bin/env python3
"""
km - Natural Language Command Line Tool
Main entry point
"""

import sys
import os
import argparse

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))

from km import (
    init_client, query_deepseek, analyze_command, 
    check_command_safety, execute_command,
    init_i18n, _, get_platform, init_platform,
    get_privilege_manager, init_privilege_manager,
    get_proxy_manager, init_proxy_manager,
    get_personalization_manager, init_personalization_manager
)

def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description=_("app_description"),
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        'instruction', 
        nargs='*',
        help=_("user_instruction")
    )
    
    parser.add_argument(
        '--lang', '--language',
        choices=['zh_CN', 'en_US', 'auto'],
        default='auto',
        help='Interface language (zh_CN=Chinese, en_US=English, auto=detect)'
    )
    
    parser.add_argument(
        '--yes', '-y',
        action='store_true',
        help='Automatically confirm execution (use with caution)'
    )
    
    parser.add_argument(
        '--version', '-v',
        action='version',
        version='km 1.2.0 - Cross-platform Natural Language Command Tool'
    )
    
    parser.add_argument(
        '--setup-personalization',
        action='store_true',
        help='Run personalization setup wizard'
    )
    
    parser.add_argument(
        '--show-config',
        action='store_true',
        help='Show current personalization configuration'
    )
    
    parser.add_argument(
        '--setup-custom-prompts',
        action='store_true', 
        help='Setup custom prompt additions'
    )
    
    return parser.parse_args()

def show_help():
    """Show usage help"""
    print(_("app_name"))
    print(_("usage"))
    print(_("example_prefix"))
    for example in _("examples"):
        print(f"  {example}")
    print("\nPersonalization Options:")
    print("  --setup-personalization     Run personalization setup wizard")
    print("  --setup-custom-prompts       Setup custom prompt additions")
    print("  --show-config               Show current configuration")

def safe_input(prompt, default=""):
    """Safe input with fallback for non-interactive environments"""
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        print("\n" + _("user_cancelled"))
        return default

def main():
    """Main function"""
    # Parse arguments first to get language preference
    args = parse_arguments()
    
    # Initialize i18n
    if args.lang == 'auto':
        i18n = init_i18n()
    else:
        i18n = init_i18n(args.lang)
    
    # Initialize platform detection
    platform = init_platform()
    
    # Initialize privilege manager
    privilege_manager = init_privilege_manager()
    
    # Initialize personalization manager
    personalization_manager = init_personalization_manager()
    
    # Handle personalization setup
    if args.setup_personalization:
        personalization_manager.setup_personalization_wizard()
        sys.exit(0)
    
    # Show configuration
    if args.show_config:
        config_summary = personalization_manager.get_config_summary()
        print(f"{_('app_name')}")
        print("=" * 50)
        print("📋 Configuration Summary:")
        for key, value in config_summary.items():
            print(f"  {key}: {value}")
        sys.exit(0)
    
    # Setup custom prompts
    if args.setup_custom_prompts:
        personalization_manager.setup_custom_prompts()
        sys.exit(0)
    
    # Check if instruction provided
    if not args.instruction:
        show_help()
        sys.exit(1)
    
    # Get user instruction
    user_instruction = " ".join(args.instruction)
    
    print(_("app_name"))
    print("=" * 50)
    
    # Show platform information
    system_info = platform.get_system_info()
    print(f"{_('platform_detected')}: {system_info['system'].title()}")
    print(f"{_('shell_detected')}: {system_info['shell'].title()}")
    print(f"{_('cross_platform_support')}")
    print()
    
    print(f"{_('user_instruction')}: {user_instruction}")
    print()
    
    # Initialize client
    client = init_client()
    if not client:
        sys.exit(1)
    
    # Query API for command
    command = query_deepseek(client, user_instruction, i18n.locale, personalization_manager)
    if not command:
        print(_("error") + ": " + _("no_valid_command"))
        sys.exit(1)
    
    print(f"{_('generated_command')}: {command}")
    
    # Platform-specific command adaptation information
    if platform.is_windows:
        adapted_command = platform.adapt_command(command)
        if adapted_command != command:
            print(f"{_('command_adapted')}: {adapted_command}")
            command = adapted_command
    
    # Analyze command meaning
    meaning = analyze_command(command)
    print(f"{_('command_meaning')}: {meaning}")
    
    # Safety check
    is_safe, safety_msg = check_command_safety(command)
    print(f"{_('safety_check')}: {safety_msg}")
    
    # Check if sudo is required
    needs_sudo, sudo_command = privilege_manager.prompt_sudo_execution(command)
    if needs_sudo:
        if args.yes:
            response = "YES"
        else:
            response = safe_input(_("confirm_sudo"))
        if response != "YES":
            print(_("sudo_execution_cancelled"))
            sys.exit(0)
        command = sudo_command  # Use sudo version
    
    if not is_safe:
        print(_("dangerous_command"))
        if args.yes:
            response = "YES"
        else:
            response = safe_input(_("confirm_dangerous"))
        if response != "YES":
            print(_("user_cancelled"))
            sys.exit(0)
    
    print()
    # Confirm execution
    if args.yes:
        response = "y"
    else:
        response = safe_input(_("confirm_execution")).lower().strip()
    
    if response in ['y', 'yes']:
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
