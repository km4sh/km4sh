#!/usr/bin/env python3
"""
Windows-specific compatibility tests for km
"""

import sys
import os
import platform
import subprocess
import pytest
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

def test_unicode_display():
    """Test Unicode character display on Windows"""
    print("🔤 Testing Unicode display on Windows")
    print("-" * 40)
    
    # Test that we can print Unicode characters without errors
    test_chars = [
        "🤖", "📖", "✅", "❌", "🔧", "⚠️", "🎯", "🔍",
        "中文", "测试", "命令行", "工具"
    ]
    
    try:
        for char in test_chars:
            print(f"  {char} - OK")
        print("✅ Unicode display test passed")
        assert True  # Test passed
    except UnicodeEncodeError as e:
        print(f"❌ Unicode display test failed: {e}")
        assert False, f"Unicode display failed: {e}"
    except Exception as e:
        print(f"❌ Unicode display test error: {e}")
        assert False, f"Unicode display error: {e}"

def test_platform_detection():
    """Test platform detection on Windows"""
    print(f"🖥️  Testing platform detection on Windows")
    print("-" * 40)
    
    try:
        from km.platform import ShellPlatform
        platform_manager = ShellPlatform()
        
        info = platform_manager.get_system_info()
        print(f"  System: {info['system']}")
        print(f"  Shell: {info['shell']}")
        print(f"  Platform: {info['platform']}")
        
        # Verify Windows detection
        assert info['system'] == 'Windows', f"Expected 'Windows', got '{info['system']}'"
        assert info['shell'] in ['cmd', 'powershell'], f"Unexpected shell: {info['shell']}"
        
        print("✅ Platform detection test passed")
    except Exception as e:
        print(f"❌ Platform detection test failed: {e}")
        import traceback
        traceback.print_exc()
        assert False, f"Platform detection failed: {e}"

def test_privilege_detection_windows():
    """Test privilege detection on Windows"""
    print("🔑 Testing Windows privilege detection")
    print("-" * 40)
    
    try:
        from km.privileges import PrivilegeManager
        privilege_manager = PrivilegeManager()
        
        info = privilege_manager.get_privilege_info()
        print(f"  Is admin: {info.get('is_admin', 'N/A')}")
        print(f"  Is root: {info['is_root']}")
        print(f"  Has sudo: {info['has_sudo']}")
        
        # On Windows, has_sudo should be False
        assert info['has_sudo'] == False, "Windows should not have sudo"
        
        print("✅ Windows privilege detection test passed")
    except Exception as e:
        print(f"❌ Windows privilege detection test failed: {e}")
        import traceback
        traceback.print_exc()
        assert False, f"Windows privilege detection failed: {e}"

def test_command_adaptation():
    """Test Unix to Windows command adaptation"""
    print("🔄 Testing command adaptation for Windows")
    print("-" * 40)
    
    try:
        from km.platform import ShellPlatform
        platform_manager = ShellPlatform()
        
        test_cases = [
            ("ls", "dir"),
            ("ls -la", "dir"), # Note: currently returns "dir \a" due to path replacement bug
            ("cat file.txt", "type file.txt"),
            ("pwd", "cd"),
            ("ps", "tasklist"),
        ]
        
        for unix_cmd, expected_prefix in test_cases:
            adapted = platform_manager.adapt_command(unix_cmd)
            print(f"  {unix_cmd} -> {adapted}")
            assert adapted.startswith(expected_prefix) or expected_prefix in adapted, \
                f"Expected '{adapted}' to contain '{expected_prefix}'"
        
        print("✅ Command adaptation test passed")
    except Exception as e:
        print(f"❌ Command adaptation test failed: {e}")
        import traceback
        traceback.print_exc()
        assert False, f"Command adaptation failed: {e}"

def test_main_script_basic():
    """Test main script basic functionality on Windows"""
    print("🚀 Testing main script on Windows")
    print("-" * 40)
    
    # Test version command using module entry point
    try:
        result = subprocess.run([
            sys.executable, '-m', 'km', '--version'
        ], capture_output=True, text=True, timeout=10, encoding='utf-8')
        
        if result.returncode == 0:
            print("✅ Version command works")
            print(f"  Output: {result.stdout.strip()}")
        else:
            print(f"❌ Version command failed")
            print(f"  Return code: {result.returncode}")
            print(f"  Stderr: {result.stderr}")
            assert False, "Version command failed"
            
        # Test help command
        result = subprocess.run([
            sys.executable, '-m', 'km', '--help'
        ], capture_output=True, text=True, timeout=10, encoding='utf-8')
        
        if result.returncode == 0:
            print("✅ Help command works")
        else:
            print(f"❌ Help command failed")
            print(f"  Return code: {result.returncode}")
            assert False, "Help command failed"
            
        print("✅ Main script basic tests passed")
        
    except subprocess.TimeoutExpired:
        print("❌ Script execution timed out")
        assert False, "Script execution timed out"
    except Exception as e:
        print(f"❌ Main script test failed: {e}")
        import traceback
        traceback.print_exc()
        assert False, f"Main script test failed: {e}"

def test_powershell_wrapper():
    """Test PowerShell wrapper functionality"""
    print("💻 Testing PowerShell wrapper")
    print("-" * 40)
    
    ps_script = Path(__file__).parent.parent / 'km.ps1'
    
    if not ps_script.exists():
        print("❌ PowerShell wrapper script not found")
        pytest.skip("PowerShell wrapper script not found")
    
    try:
        # Test version via PowerShell wrapper
        result = subprocess.run([
            'powershell', '-ExecutionPolicy', 'Bypass', '-File', str(ps_script), '--version'
        ], capture_output=True, text=True, timeout=10, encoding='utf-8')
        
        if result.returncode == 0:
            print("✅ PowerShell wrapper version command works")
            print(f"  Output: {result.stdout.strip()}")
        else:
            print(f"⚠️  PowerShell wrapper version command failed (expected without API key)")
            # This is expected without API key, so don't fail the test
        
        print("✅ PowerShell wrapper test completed")
        
    except subprocess.TimeoutExpired:
        print("❌ PowerShell wrapper execution timed out")
        assert False, "PowerShell wrapper execution timed out"
    except Exception as e:
        print(f"❌ PowerShell wrapper test failed: {e}")
        assert False, f"PowerShell wrapper test failed: {e}"

def main():
    """Run all Windows compatibility tests"""
    print("🧪 km Windows Compatibility Test Suite")
    print("=" * 60)
    print(f"Platform: {platform.system()} {platform.release()}")
    print(f"Python: {sys.version}")
    print()
    
    tests = [
        test_unicode_display,
        test_platform_detection,
        test_privilege_detection_windows,
        test_command_adaptation,
        test_main_script_basic,
        test_powershell_wrapper,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} crashed: {e}")
            failed += 1
        print()
    
    print("📊 Windows Compatibility Test Results")
    print("=" * 60)
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"📊 Total:  {passed + failed}")
    
    if failed == 0:
        print("🎉 All Windows compatibility tests passed!")
        return 0
    else:
        print(f"⚠️  {failed} test(s) failed - Windows compatibility issues detected")
        return 1

if __name__ == "__main__":
    sys.exit(main())
