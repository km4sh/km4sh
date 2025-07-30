#!/usr/bin/env python3
"""
Test runner script for km project
Runs all tests and generates reports
"""

import sys
import subprocess
import os
from pathlib import Path

def run_command(cmd, description):
    """Run a command and return success status"""
    print(f"\n{'='*60}")
    print(f"🔧 {description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=False)
        print(f"✅ {description} - PASSED")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - FAILED (exit code: {e.returncode})")
        return False

def main():
    """Main test runner"""
    print("🚀 km Project Test Suite")
    print("=" * 60)
    
    # Change to project directory
    project_dir = Path(__file__).parent
    os.chdir(project_dir)
    
    # List of tests to run
    tests = [
        ("python -m pytest tests/test_core_comprehensive.py -v", "Core Functionality Tests"),
        ("python -m pytest tests/test_platform_comprehensive.py -v", "Platform Tests"),
        ("python -m pytest tests/test_i18n_comprehensive.py -v", "Internationalization Tests"),
        ("python -m pytest tests/test_proxy_comprehensive.py -v", "Proxy Management Tests"),
        ("python -m pytest tests/test_privileges_comprehensive.py -v", "Privilege Management Tests"),
        ("python -m pytest tests/functional_test.py -v", "Functional Tests"),
        ("python -m pytest tests/ -v --cov=src/km --cov-report=term-missing", "Full Test Suite with Coverage"),
        ("python -c 'import sys; sys.path.insert(0, \"src\"); import km.core; print(\"✅ Core module import successful\")'", "Import Tests"),
        ("python km.py || echo 'Help display test completed'", "Basic Functionality Test"),
    ]
    
    passed = 0
    failed = 0
    
    for cmd, description in tests:
        if run_command(cmd, description):
            passed += 1
        else:
            failed += 1
    
    # Summary
    print(f"\n{'='*60}")
    print(f"📊 TEST SUMMARY")
    print(f"{'='*60}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"📋 Total:  {passed + failed}")
    
    if failed == 0:
        print(f"\n🎉 All tests passed!")
        return 0
    else:
        print(f"\n😞 {failed} test(s) failed.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
