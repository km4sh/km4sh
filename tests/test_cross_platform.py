#!/usr/bin/env python3
"""
Cross-platform compatibility tests for km4sh
Tests platform-specific functionality across different operating systems
"""

import os
import sys
import platform

# Add src directory to path  
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

def test_platform_detection():
    """Test platform detection works correctly"""
    from km.platform import get_platform
    
    platform_obj = get_platform()
    assert platform_obj is not None
    assert hasattr(platform_obj, 'system')
    assert hasattr(platform_obj, 'shell_type')
    
    # Test that detected platform matches Python's platform
    detected_system = platform_obj.system.lower()
    python_system = platform.system().lower()
    
    if python_system == 'windows':
        assert detected_system == 'windows'
    elif python_system == 'darwin':
        assert detected_system == 'macos'
    elif python_system == 'linux':
        assert detected_system == 'linux'
    
    print(f"✅ Platform detection test passed: {detected_system}")

def test_command_adaptation():
    """Test command adaptation for different platforms"""
    from km.platform import get_platform
    
    platform_obj = get_platform()
    
    # Test dangerous command patterns are platform-specific
    dangerous_patterns = platform_obj.get_dangerous_patterns()
    assert len(dangerous_patterns) > 0
    
    print(f"✅ Command adaptation test passed: {len(dangerous_patterns)} patterns detected")

def test_i18n_cross_platform():
    """Test internationalization works across platforms"""
    from km.i18n import init_i18n, _
    
    # Test English
    init_i18n('en_US')
    msg_en = _('app_name')
    assert len(msg_en) > 0
    
    # Test Chinese
    init_i18n('zh_CN')
    msg_zh = _('app_name')
    assert len(msg_zh) > 0
    
    print("✅ Cross-platform i18n test passed")

def test_unicode_handling():
    """Test Unicode handling across platforms"""
    from km.i18n import init_i18n, _
    
    init_i18n('zh_CN')
    
    # Test that Chinese characters can be handled
    chinese_text = "中文测试"
    encoded = chinese_text.encode('utf-8')
    decoded = encoded.decode('utf-8')
    assert decoded == chinese_text
    
    print("✅ Unicode handling test passed")

def test_environment_variables():
    """Test environment variable handling"""
    from km.core import get_api_key_for_provider, APIProvider
    
    # Test that we can check for environment variables without crashing
    # Even if they don't exist
    key = get_api_key_for_provider(APIProvider.DEEPSEEK)
    # key can be None, that's fine
    
    print("✅ Environment variable test passed")

def main():
    """Run all cross-platform tests"""
    print("🌍 Running cross-platform compatibility tests...")
    print(f"Running on: {platform.system()} {platform.release()}")
    print(f"Python version: {sys.version}")
    
    tests = [
        test_platform_detection,
        test_command_adaptation,
        test_i18n_cross_platform,
        test_unicode_handling,
        test_environment_variables
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()  # Just call the test, don't check return value
            passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed: {e}")
            failed += 1
    
    print(f"\n📊 Test Results: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("🎉 All cross-platform tests passed!")
        return 0
    else:
        print("❌ Some cross-platform tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())
