#!/usr/bin/env python3
"""
Test suite for cross-platform functionality
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km import get_platform, init_platform, init_i18n, _

def test_platform_detection():
    """Test platform detection functionality"""
    print("🖥️  Testing platform detection")
    print("-" * 40)
    
    platform = init_platform()
    system_info = platform.get_system_info()
    
    print(f"✅ System: {system_info['system']}")
    print(f"✅ Shell: {system_info['shell']}")
    print(f"✅ Platform: {system_info['platform']}")
    print(f"✅ Python: {system_info['python_version']}")
    print(f"✅ Architecture: {system_info['architecture']}")
    
    # Test platform flags
    print(f"✅ Is Windows: {platform.is_windows}")
    print(f"✅ Is macOS: {platform.is_macos}")
    print(f"✅ Is Linux: {platform.is_linux}")
    
    print()

def test_command_adaptation():
    """Test command adaptation for different platforms"""
    print("🔄 Testing command adaptation")
    print("-" * 40)
    
    platform = get_platform()
    
    # Test cases for command adaptation
    test_commands = [
        "ls -la",
        "ls",
        "cat file.txt",
        "rm file.txt",
        "rm -rf folder",
        "cp file1.txt file2.txt",
        "cp -r folder1 folder2",
        "mv file1.txt file2.txt",
        "mkdir newfolder",
        "grep 'pattern' file.txt",
        "find . -name '*.py'",
        "ps aux",
        "kill 1234",
        "df -h"
    ]
    
    for command in test_commands:
        adapted = platform.adapt_command(command)
        status = "🔄" if adapted != command else "✅"
        print(f"  {status} '{command}' -> '{adapted}'")
    
    print()

def test_dangerous_patterns():
    """Test dangerous command pattern detection"""
    print("🔒 Testing dangerous command patterns")
    print("-" * 40)
    
    platform = get_platform()
    dangerous_patterns = platform.get_dangerous_patterns()
    
    print(f"✅ Found {len(dangerous_patterns)} dangerous patterns for {platform.system}")
    
    # Test some potentially dangerous commands
    test_commands = [
        "ls -la",  # Safe
        "rm file.txt",  # Safe
        "rm -rf /",  # Dangerous on Unix
        "rm -rf *",  # Dangerous on Unix
        "format c:",  # Dangerous on Windows
        "del /s *",  # Dangerous on Windows
        "dd if=/dev/zero of=/dev/sda",  # Dangerous on Unix
    ]
    
    for command in test_commands:
        # Check if command matches any dangerous pattern
        is_dangerous = any(
            __import__('re').search(pattern, command, __import__('re').IGNORECASE)
            for pattern in dangerous_patterns
        )
        status = "⚠️ " if is_dangerous else "✅"
        safety = "DANGEROUS" if is_dangerous else "SAFE"
        print(f"  {status} '{command}' -> {safety}")
    
    print()

def test_environment_variables():
    """Test platform-specific environment variables"""
    print("🌍 Testing environment variables")
    print("-" * 40)
    
    platform = get_platform()
    env_vars = platform.get_environment_variables()
    
    for key, value in env_vars.items():
        print(f"✅ {key}: {value}")
    
    print()

def test_execution_method():
    """Test safe execution method detection"""
    print("🚀 Testing execution method")
    print("-" * 40)
    
    platform = get_platform()
    shell_cmd, shell_kwargs = platform.get_safe_execution_method()
    
    print(f"✅ Shell command: {shell_cmd}")
    print(f"✅ Shell kwargs: {shell_kwargs}")
    
    print()

def test_multilingual_platform():
    """Test platform information in multiple languages"""
    print("🌍 Testing multilingual platform information")
    print("-" * 40)
    
    platform = get_platform()
    
    for lang in ['zh_CN', 'en_US']:
        init_i18n(lang)
        print(f"Testing with {lang}:")
        
        # Test platform-related messages
        messages_to_test = [
            "platform_detected",
            "shell_detected", 
            "cross_platform_support",
            "command_adapted"
        ]
        
        for msg_key in messages_to_test:
            try:
                message = _(msg_key)
                status = "✅" if message != msg_key else "❌"
                print(f"  {status} {msg_key}: {message}")
            except:
                print(f"  ❌ {msg_key}: Missing translation")
        print()

def main():
    """Run all tests"""
    print("🧪 km Cross-Platform Test Suite")
    print("=" * 60)
    print()
    
    test_platform_detection()
    test_command_adaptation()
    test_dangerous_patterns()
    test_environment_variables()
    test_execution_method()
    test_multilingual_platform()
    
    print("🎉 All cross-platform tests completed!")

if __name__ == "__main__":
    main()
