#!/usr/bin/env python3
"""
CLI entry point for km4sh - Cross-platform natural language to shell command tool
"""

import sys
from typing import Optional, List

from km.core import process_request, print_error, print_info
from km.i18n import init_i18n, _


def main(args: Optional[List[str]] = None) -> int:
    """
    Main entry point for the km command line interface.
    
    Args:
        args: Command line arguments. If None, uses sys.argv[1:]
        
    Returns:
        Exit code (0 for success, 1 for error)
    """
    if args is None:
        args = sys.argv[1:]
    
    # Setup internationalization
    init_i18n()
    
    try:
        # Handle help flag
        if not args or args[0] in ['-h', '--help', 'help']:
            print_info(f"[*] {_('km_help')}")
            return 0
            
        # Handle version flag
        if args[0] in ['-v', '--version', 'version']:
            print_info(f"[*] km4sh v1.3.0")
            return 0
        
        # Handle config flag
        if args[0] in ['-c', '--config', 'config']:
            from km.config_manager import ConfigManager
            config_manager = ConfigManager()
            config_manager.show_main_menu()
            return 0
        
        # Check for verbose flag
        verbose = False
        if '--verbose' in args:
            verbose = True
            args.remove('--verbose')
        
        # Join all arguments as the natural language query
        query = ' '.join(args)
        
        # Process the request
        success = process_request(query, verbose=verbose)
        return 0 if success else 1
        
    except KeyboardInterrupt:
        print_info(f"\n")
        print_error(f"[X] {_('operation_cancelled')}")
        return 130  # Standard exit code for SIGINT
        
    except Exception as e:
        error_msg = _("unexpected_error").format(error=str(e))
        print_info(f"")
        print_error(f"[X] {error_msg}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
