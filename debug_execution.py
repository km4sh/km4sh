#!/usr/bin/env python3
"""
Debug script to isolate the execution error
"""

import os
import sys
import traceback

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from km.platform import get_platform
from km.core import execute_command

def test_platform_execution():
    """Test platform execution directly"""
    try:
        platform = get_platform()
        print(f"Platform: {platform.system}")
        print(f"Shell: {platform.shell_type}")
        
        # Test simple command
        command = "echo hello"
        print(f"Testing command: {command}")
        
        result = platform.execute_command(command, capture_output=False)
        print(f"Return code: {result.returncode}")
        
    except Exception as e:
        print(f"Error in platform execution: {e}")
        traceback.print_exc()

def test_core_execution():
    """Test core execute_command function"""
    try:
        command = "echo hello"
        print(f"Testing execute_command with: {command}")
        
        success = execute_command(command)
        print(f"Execution success: {success}")
        
    except Exception as e:
        print(f"Error in core execution: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    print("=== Testing Platform Execution ===")
    test_platform_execution()
    
    print("\n=== Testing Core Execution ===")
    test_core_execution()
