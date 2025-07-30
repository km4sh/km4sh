#!/usr/bin/env python3
"""
Debug script to check shell detection
"""

import os
import sys

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from km.platform import get_platform

def test_shell_detection():
    """Test shell detection"""
    platform = get_platform()
    print(f"System: {platform.system}")
    print(f"Shell type: {platform.shell_type}")
    print(f"Is Windows: {platform.is_windows}")
    
    print("\nEnvironment variables:")
    print(f"COMSPEC: {os.environ.get('COMSPEC', 'Not set')}")
    print(f"PSModulePath: {os.environ.get('PSModulePath', 'Not set')[:100]}...")
    print(f"SHELL: {os.environ.get('SHELL', 'Not set')}")
    
    shell_cmd, shell_kwargs = platform.get_safe_execution_method()
    print(f"\nSafe execution method: {shell_cmd}")
    print(f"Shell kwargs: {shell_kwargs}")

if __name__ == "__main__":
    test_shell_detection()
