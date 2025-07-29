#!/usr/bin/env python3
"""
Test suite for privilege management functionality
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km import get_privilege_manager, init_privilege_manager, init_i18n, _

def test_privilege_detection():
    """Test privilege detection functionality"""
    print("🔑 Testing privilege detection")
    print("-" * 40)
    
    privilege_manager = init_privilege_manager()
    info = privilege_manager.get_privilege_info()
    
    print(f"✅ Is root: {info['is_root']}")
    print(f"✅ Has sudo: {privilege_manager.has_sudo}")
    print(f"✅ User ID: {info['user_id']}")
    print(f"✅ Effective User ID: {info['effective_user_id']}")
    print(f"✅ Groups: {info.get('groups', 'N/A')}")
    
    print()

def test_sudo_requirement_detection():
    """Test sudo requirement detection"""
    print("🔒 Testing sudo requirement detection")
    print("-" * 40)
    
    privilege_manager = get_privilege_manager()
    
    # Test cases for commands that should/shouldn't require sudo
    test_commands = [
        # Safe commands (no sudo needed)
        ("ls -la", False),
        ("cat file.txt", False),
        ("grep pattern file.txt", False),
        ("find . -name '*.py'", False),
        ("python script.py", False),
        
        # Commands that typically need sudo
        ("apt install package", True),
        ("yum update", True),
        ("systemctl start service", True),
        ("cp file.txt /etc/config", True),
        ("chmod 644 /etc/hosts", True),
        ("useradd newuser", True),
        ("mount /dev/sda1 /mnt", True),
        ("iptables -A INPUT -p tcp --dport 80 -j ACCEPT", True),
        
        # Edge cases
        ("echo 'test' > /etc/test.conf", True),  # Redirect to /etc
        ("cat file >> /var/log/test.log", True),  # Append to /var/log
        ("sudo ls", False),  # Already has sudo
    ]
    
    for command, expected_sudo in test_commands:
        requires_sudo, reason = privilege_manager.requires_sudo(command)
        status = "✅" if requires_sudo == expected_sudo else "❌"
        sudo_status = "SUDO REQUIRED" if requires_sudo else "NO SUDO"
        print(f"  {status} '{command}' -> {sudo_status}")
        if requires_sudo:
            print(f"      Reason: {reason}")
    
    print()

def test_sudo_command_generation():
    """Test sudo command generation"""
    print("⚡ Testing sudo command generation")
    print("-" * 40)
    
    privilege_manager = get_privilege_manager()
    
    test_commands = [
        "apt install vim",
        "systemctl restart nginx",
        "cp config.txt /etc/",
        "sudo ls",  # Already has sudo
        "echo 'test' > /etc/config",
    ]
    
    for command in test_commands:
        sudo_command = privilege_manager.get_sudo_command(command)
        print(f"  Original: {command}")
        print(f"  Sudo:     {sudo_command}")
        print()

def test_multilingual_privilege_messages():
    """Test privilege messages in multiple languages"""
    print("🌍 Testing multilingual privilege messages")
    print("-" * 40)
    
    privilege_manager = get_privilege_manager()
    
    for lang in ['zh_CN', 'en_US']:
        init_i18n(lang)
        print(f"Testing with {lang}:")
        
        # Test privilege-related messages
        messages_to_test = [
            "running_as_root",
            "requires_sudo_privileges",
            "no_sudo_required",
            "sudo_required_notice",
            "confirm_sudo"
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
    print("🧪 km Privilege Management Test Suite")
    print("=" * 60)
    print()
    
    test_privilege_detection()
    test_sudo_requirement_detection()
    test_sudo_command_generation()
    test_multilingual_privilege_messages()
    
    print("🎉 All privilege management tests completed!")

if __name__ == "__main__":
    main()
