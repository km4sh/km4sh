#!/usr/bin/env python3
"""
Test suite for km with i18n support
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km import analyze_command, check_command_safety, init_i18n, _

def test_i18n_support():
    """Test internationalization support"""
    print("🌍 Testing i18n support")
    print("-" * 40)
    
    # Test Chinese
    init_i18n('zh_CN')
    assert _("app_name") == "km - 中文命令行工具"
    assert _("safe_command") == "✅ 命令看起来安全"
    print("✅ Chinese (zh_CN) localization works")
    
    # Test English
    init_i18n('en_US')
    assert _("app_name") == "km - Natural Language Command Tool"
    assert _("safe_command") == "✅ Command looks safe"
    print("✅ English (en_US) localization works")
    
    print()

def test_analyze_command_multilang():
    """Test command analysis with multiple languages"""
    print("🧪 Testing command analysis (multilingual)")
    print("-" * 40)
    
    # Test cases with expected keywords for each language
    test_cases = [
        {
            "command": "ls -la",
            "zh_CN_keywords": ["列出", "文件", "详细"],
            "en_US_keywords": ["list", "files", "detail"]
        },
        {
            "command": "find . -type f -name '*.py'",
            "zh_CN_keywords": ["查找", "文件"],
            "en_US_keywords": ["find", "files"]
        },
        {
            "command": "rm -rf /tmp/test",
            "zh_CN_keywords": ["删除", "递归"],
            "en_US_keywords": ["delete", "recursive"]
        },
        {
            "command": "mkdir test_folder",
            "zh_CN_keywords": ["创建", "文件夹"],
            "en_US_keywords": ["create", "folder"]
        },
        {
            "command": "grep -r 'hello' .",
            "zh_CN_keywords": ["搜索", "文本"],
            "en_US_keywords": ["search", "text"]
        }
    ]
    
    for lang in ['zh_CN', 'en_US']:
        init_i18n(lang)
        print(f"Testing with {lang}:")
        
        for test_case in test_cases:
            command = test_case["command"]
            expected_keywords = test_case[f"{lang}_keywords"]
            
            result = analyze_command(command)
            # Check if any expected keyword is in the result (case insensitive)
            success = any(keyword.lower() in result.lower() for keyword in expected_keywords)
            status = "✅" if success else "❌"
            print(f"  {status} '{command}' -> {result}")
        print()

def test_safety_check_multilang():
    """Test safety check with multiple languages"""
    print("🔒 Testing safety check (multilingual)")
    print("-" * 40)
    
    test_cases = [
        # Safe commands
        ("ls -la", True),
        ("find . -name '*.txt'", True),
        ("mkdir test", True),
        
        # Dangerous commands  
        ("rm -rf /", False),
        ("rm -rf *", False),
        ("dd if=/dev/zero of=/dev/sda", False),
    ]
    
    for lang in ['zh_CN', 'en_US']:
        init_i18n(lang)
        print(f"Testing with {lang}:")
        
        for command, expected_safe in test_cases:
            is_safe, message = check_command_safety(command)
            status = "✅" if is_safe == expected_safe else "❌"
            print(f"  {status} '{command}' -> Safe: {is_safe}, Message: {message}")
        print()

def main():
    """Run all tests"""
    print("🧪 km Multilingual Test Suite")
    print("=" * 60)
    print()
    
    test_i18n_support()
    test_analyze_command_multilang()
    test_safety_check_multilang()
    
    print("🎉 All tests completed!")

if __name__ == "__main__":
    main()
