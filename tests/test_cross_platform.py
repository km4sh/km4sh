#!/usr/bin/env python3
"""
Cross-platform compatibility tests for km
"""

import sys
import os
import platform
import subprocess
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

def test_privilege_manager():
    """Test privilege manager works on all platforms"""
    print(f"[TEST] Testing privilege manager on {platform.system()}")
    
    try:
        from km.privileges import PrivilegeManager
        pm = PrivilegeManager()
        
        print(f"[PASS] PrivilegeManager initialized successfully")
        print(f"  - is_root: {pm.is_root}")
        print(f"  - has_sudo: {pm.has_sudo}")
        print(f"  - Platform: {platform.system()}")
        
        return True
    except Exception as e:
        print(f"[FAIL] PrivilegeManager failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_main_script():
    """Test main script runs without errors"""
    print(f"[TEST] Testing main script functionality")
    
    script_path = Path(__file__).parent.parent / 'km.py'
    
    # Test version command
    try:
        result = subprocess.run([sys.executable, str(script_path), '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"[PASS] Version command works")
        else:
            print(f"[FAIL] Version command failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"[FAIL] Version command exception: {e}")
        return False
    
    # Test help command
    try:
        result = subprocess.run([sys.executable, str(script_path), '--help'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0 and 'usage:' in result.stdout.lower():
            print(f"[PASS] Help command works")
        else:
            print(f"[FAIL] Help command failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"[FAIL] Help command exception: {e}")
        return False
    
    # Test show-config command
    try:
        result = subprocess.run([sys.executable, str(script_path), '--show-config'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"[PASS] Show-config command works")
            return True
        else:
            print(f"[FAIL] Show-config command failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"[FAIL] Show-config command exception: {e}")
        return False

def main():
    """Run all cross-platform tests"""
    print(f"=== Cross-Platform Compatibility Tests ===")
    print(f"Platform: {platform.system()} {platform.release()}")
    print(f"Python: {sys.version}")
    print("")
    
    all_passed = True
    
    # Test privilege manager
    if not test_privilege_manager():
        all_passed = False
    print("")
    
    # Test main script
    if not test_main_script():
        all_passed = False
    print("")
    
    if all_passed:
        print("[SUCCESS] All cross-platform tests passed!")
        sys.exit(0)
    else:
        print("[FAILED] Some cross-platform tests failed!")
        sys.exit(1)

if __name__ == '__main__':
    main()
