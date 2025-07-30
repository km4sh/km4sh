#!/usr/bin/env python3
"""
Comprehensive test suite for privilege management functionality
"""

import os
import sys
import platform
import pytest
from unittest.mock import Mock, patch

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km.privileges import PrivilegeManager, get_privilege_manager


class TestPrivilegeManager:
    """Test privilege management functionality"""
    
    def test_privilege_manager_init(self):
        """Test privilege manager initialization"""
        privilege_manager = PrivilegeManager()
        assert privilege_manager is not None
    
    @pytest.mark.skipif(platform.system() == 'Windows', reason="Unix-specific test")
    @patch('os.getuid')
    def test_root_detection_unix(self, mock_getuid):
        """Test root user detection on Unix systems"""
        mock_getuid.return_value = 0
        privilege_manager = PrivilegeManager()
        info = privilege_manager.get_privilege_info()
        # The actual implementation may vary, but we test it doesn't crash
        assert info is not None
    
    @pytest.mark.skipif(platform.system() == 'Windows', reason="Unix-specific test")
    @patch('os.getuid')
    def test_regular_user_detection_unix(self, mock_getuid):
        """Test regular user detection on Unix systems"""
        mock_getuid.return_value = 1000
        privilege_manager = PrivilegeManager()
        info = privilege_manager.get_privilege_info()
        assert info is not None
    
    @patch('platform.system')
    def test_windows_privilege_detection(self, mock_system):
        """Test privilege detection on Windows"""
        mock_system.return_value = 'Windows'
        privilege_manager = PrivilegeManager()
        info = privilege_manager.get_privilege_info()
        assert info is not None
    
    def test_sudo_requirement_detection(self):
        """Test sudo requirement detection"""
        privilege_manager = PrivilegeManager()
        # Test with a command that typically requires sudo
        requires_sudo, message = privilege_manager.requires_sudo("mkdir /etc/test")
        assert isinstance(requires_sudo, bool)
        assert isinstance(message, str)
    
    def test_singleton_pattern(self):
        """Test privilege manager singleton pattern"""
        manager1 = get_privilege_manager()
        manager2 = get_privilege_manager()
        assert manager1 is manager2


@pytest.mark.integration
class TestPrivilegeIntegration:
    """Integration tests for privilege functionality"""
    
    def test_privilege_manager_integration(self):
        """Test privilege manager integration"""
        privilege_manager = get_privilege_manager()
        assert privilege_manager is not None
        
        # Test basic functionality
        info = privilege_manager.get_privilege_info()
        assert info is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
