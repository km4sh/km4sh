#!/usr/bin/env python3
"""
Functional test suite for km command line tool
Tests core functionality without requiring API keys
"""

import os
import sys
import subprocess
import tempfile
import json
from pathlib import Path


def run_command(cmd, input_text=None, timeout=10):
    """Run a command and return result"""
    try:
        result = subprocess.run(
            cmd,
            input=input_text,
            capture_output=True,
            text=True,
            timeout=timeout,
            shell=True if isinstance(cmd, str) else False
        )
        return result
    except subprocess.TimeoutExpired:
        print(f"⏰ Command timed out: {cmd}")
        return None
    except Exception as e:
        print(f"[FAIL] Command failed: {cmd}, Error: {e}")
        return None


def test_basic_functionality():
    """Test basic CLI functionality"""
    print("🧪 Testing basic functionality...")
    
    # Test help
    result = run_command([sys.executable, "km.py"])
    if result and result.returncode == 1:
        print("[PASS] Help display works")
    else:
        print("[FAIL] Help display failed")
    
    # Test version
    result = run_command([sys.executable, "km.py", "--version"])
    if result and ("1.2.0" in result.stderr or "1.2.0" in result.stdout):
        print("[PASS] Version display works")
    else:
        print("[FAIL] Version display failed")
    
    # Test language options
    for lang in ['zh_CN', 'en_US']:
        result = run_command([sys.executable, "km.py", "--lang", lang, "--show-config"])
        if result and result.returncode == 0:
            print(f"[PASS] Language {lang} works")
        else:
            print(f"[FAIL] Language {lang} failed")


def test_personalization():
    """Test personalization features"""
    print("🎯 Testing personalization...")
    
    with tempfile.TemporaryDirectory() as temp_dir:
        env = os.environ.copy()
        env['HOME'] = temp_dir
        
        # Test show config (empty)
        result = run_command([sys.executable, "km.py", "--show-config"])
        if result and result.returncode == 0 and "Configuration Summary" in result.stdout:
            print("[PASS] Config display works")
        else:
            print("[FAIL] Config display failed")
        
        # Test personalization setup cancellation
        result = subprocess.run(
            [sys.executable, "km.py", "--setup-personalization"],
            input="\n",
            capture_output=True,
            text=True,
            timeout=10,
            env=env
        )
        if result.returncode == 0:
            print("[PASS] Personalization setup cancellation works")
        else:
            print("[FAIL] Personalization setup failed")
        
        # Test custom prompts setup
        result = subprocess.run(
            [sys.executable, "km.py", "--setup-custom-prompts"],
            input="5\n",  # Exit option
            capture_output=True,
            text=True,
            timeout=10,
            env=env
        )
        if result.returncode == 0:
            print("[PASS] Custom prompts setup works")
        else:
            print("[FAIL] Custom prompts setup failed")


def test_platform_detection():
    """Test platform detection"""
    print("🖥️  Testing platform detection...")
    
    # Get the correct path to src directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    src_path = os.path.join(project_root, 'src')
    
    test_code = f"""
import sys
sys.path.insert(0, r'{src_path}')
try:
    from km.platform import ShellPlatform
    platform = ShellPlatform()
    info = platform.get_system_info()
    print(f"System: {{info['system']}}")
    print(f"Shell: {{info['shell']}}")
    print("Platform detection: SUCCESS")
except Exception as e:
    print(f"Platform detection: FAILED - {{e}}")
"""
    
    result = run_command([sys.executable, "-c", test_code])
    if result and "Platform detection: SUCCESS" in result.stdout:
        print("[PASS] Platform detection works")
    else:
        print("[FAIL] Platform detection failed")
        if result:
            print(f"   Output: {result.stdout}")
            print(f"   Error: {result.stderr}")


def test_privilege_management():
    """Test privilege management"""
    print("🔐 Testing privilege management...")
    
    # Get the correct path to src directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    src_path = os.path.join(project_root, 'src')
    
    test_code = f"""
import sys
sys.path.insert(0, r'{src_path}')
try:
    from km.privileges import PrivilegeManager
    manager = PrivilegeManager()
    safe = manager.requires_sudo('ls -la')
    danger = manager.requires_sudo('rm -rf /')
    print(f"Safe command requires sudo: {{safe}}")
    print(f"Dangerous command requires sudo: {{danger}}")
    print("Privilege management: SUCCESS")
except Exception as e:
    print(f"Privilege management: FAILED - {{e}}")
"""
    
    result = run_command([sys.executable, "-c", test_code])
    if result and "Privilege management: SUCCESS" in result.stdout:
        print("[PASS] Privilege management works")
    else:
        print("[FAIL] Privilege management failed")
        if result:
            print(f"   Output: {result.stdout}")
            print(f"   Error: {result.stderr}")


def test_proxy_detection():
    """Test proxy detection"""
    print("🌐 Testing proxy detection...")
    
    # Get the correct path to src directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    src_path = os.path.join(project_root, 'src')
    
    test_code = f"""
import sys
sys.path.insert(0, r'{src_path}')
try:
    from km.proxy import ProxyManager
    manager = ProxyManager()
    recommendation = manager.get_proxy_recommendation()
    print(f"Proxy recommendation type: {{type(recommendation)}}")
    print("Proxy detection: SUCCESS")
except Exception as e:
    print(f"Proxy detection: FAILED - {{e}}")
"""
    
    result = run_command([sys.executable, "-c", test_code])
    if result and "Proxy detection: SUCCESS" in result.stdout:
        print("[PASS] Proxy detection works")
    else:
        print("[FAIL] Proxy detection failed")
        if result:
            print(f"   Output: {result.stdout}")
            print(f"   Error: {result.stderr}")


def test_without_api_key():
    """Test behavior without API key"""
    print("🔑 Testing without API key...")
    
    env = os.environ.copy()
    env.pop('DEEPSEEK_API_KEY', None)
    
    result = subprocess.run(
        [sys.executable, "km.py", "test command"],
        capture_output=True,
        text=True,
        timeout=10,
        env=env
    )
    
    if result.returncode == 1 and "DEEPSEEK_API_KEY" in result.stdout:
        print("[PASS] API key validation works")
    else:
        print("[FAIL] API key validation failed")


def test_installation_script():
    """Test installation script"""
    print("📦 Testing installation script...")
    
    if os.path.exists("scripts/install_oneclick.sh"):
        result = run_command(["bash", "scripts/install_oneclick.sh", "--dry-run"])
        if result and result.returncode == 0:
            print("[PASS] Installation script works")
        else:
            print("[FAIL] Installation script failed")
    else:
        print("[WARN]  Installation script not found")


def main():
    """Run all tests"""
    # Use ASCII-safe symbols for Windows compatibility
    print("Starting km functional tests...")
    print("=" * 50)
    
    # Change to script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    os.chdir(parent_dir)
    
    test_functions = [
        test_basic_functionality,
        test_personalization,
        test_platform_detection,
        test_privilege_management,
        test_proxy_detection,
        test_without_api_key,
        test_installation_script
    ]
    
    for test_func in test_functions:
        try:
            test_func()
            print()
        except Exception as e:
            print(f"[FAIL] Test {test_func.__name__} crashed: {e}")
            print()
    
    print("=" * 50)
    print("[PASS] Functional tests completed!")


if __name__ == "__main__":
    main()
