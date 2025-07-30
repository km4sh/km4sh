#!/usr/bin/env python3
"""
Test suite for platform-specific functionality
"""

import os
import sys
import pytest
from unittest.mock import Mock, patch

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km.platform import ShellPlatform, get_platform


class TestShellPlatform:
    """Test shell platform detection and adaptation"""
    
    def test_platform_detection(self):
        """Test platform detection"""
        platform = ShellPlatform()
        assert platform.system in ['windows', 'linux', 'darwin']
        assert platform.shell_type in ['cmd', 'powershell', 'bash', 'zsh', 'fish']
    
    @patch('platform.system')
    def test_windows_detection(self, mock_system):
        """Test Windows platform detection"""
        mock_system.return_value = 'Windows'
        platform = ShellPlatform()
        assert platform.is_windows is True
        assert platform.is_linux is False
        assert platform.is_macos is False
    
    @patch('platform.system')
    def test_linux_detection(self, mock_system):
        """Test Linux platform detection"""
        mock_system.return_value = 'Linux'
        platform = ShellPlatform()
        assert platform.is_linux is True
        assert platform.is_windows is False
        assert platform.is_macos is False
    
    def test_adapt_command_unix(self):
        """Test command adaptation for Unix systems"""
        with patch('platform.system', return_value='Linux'):
            platform = ShellPlatform()
            result = platform.adapt_command("ls -la")
            assert result == "ls -la"  # No adaptation needed
    
    def test_adapt_command_windows_ls(self):
        """Test ls command adaptation for Windows"""
        with patch('platform.system', return_value='Windows'):
            platform = ShellPlatform()
            result = platform.adapt_command("ls -la")
            assert "dir" in result.lower()
    
    def test_adapt_command_windows_cat(self):
        """Test cat command adaptation for Windows"""
        with patch('platform.system', return_value='Windows'):
            platform = ShellPlatform()
            result = platform.adapt_command("cat file.txt")
            assert "type" in result.lower()
    
    def test_get_dangerous_patterns(self):
        """Test dangerous pattern detection"""
        platform = ShellPlatform()
        patterns = platform.get_dangerous_patterns()
        assert isinstance(patterns, list)
        assert len(patterns) > 0
    
    def test_get_safe_execution_method(self):
        """Test safe execution method detection"""
        platform = ShellPlatform()
        shell_cmd, shell_kwargs = platform.get_safe_execution_method()
        assert isinstance(shell_cmd, list)
        assert isinstance(shell_kwargs, dict)
        assert 'shell' in shell_kwargs


class TestPlatformUtils:
    """Test platform utility functions"""
    
    def test_get_platform_singleton(self):
        """Test platform singleton pattern"""
        platform1 = get_platform()
        platform2 = get_platform()
        assert platform1 is platform2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
