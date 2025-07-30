#!/usr/bin/env python3
"""
Cross-platform compatibility tests for km4sh
Tests platform-specific functionality across different operating systems
"""

import os
import sys
import platform

# Add src directory to path  
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

def test_platform_detection():
    """Test platform detection works correctly"""
    from km.platform import get_platform
    
    platform_obj = get_platform()
    assert platform_obj is not None
    assert hasattr(platform_obj, "system")
    assert hasattr(platform_obj, "shell_type")
    
    # Test that detected platform matches Python"s platform
    detected_system = platform_obj.system.lower()
    python_system = platform.system().lower()
    
    if python_system == "windows":
        assert detected_system == "windows"
    elif python_system == "darwin":
        assert detected_system == "macos"
    elif python_system == "linux":
        assert detected_system == "linux"
    
    print(f"Platform detection test passed: {detected_system}")

def test_command_adaptation():
    """Test command adaptation for different platforms"""
    from km.platform import get_platform
    
    platform_obj = get_platform()
    
    # Test dangerous command patterns are platform-specific
    dangerous_patterns = platform_obj.get_dangerous_patterns()
    assert len(dangerous_patterns) > 0
    
    print(f"Command adaptation test passed: {len(dangerous_patterns)} patterns detected")

def main():
    """Run all cross-platform tests"""
    print("Running cross-platform compatibility tests...")
    print(f"Running on: {platform.system()} {platform.release()}")
    
    tests = [test_platform_detection, test_command_adaptation]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"Test {test.__name__} failed: {e}")
            failed += 1
    
    print(f"Test Results: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("All cross-platform tests passed!")
        return 0
    else:
        print("Some cross-platform tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())
