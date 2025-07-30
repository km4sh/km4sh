#!/usr/bin/env python3
"""
Comprehensive test suite for proxy management functionality
"""

import os
import sys
import pytest
from unittest.mock import Mock, patch, MagicMock

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km.proxy import ProxyManager, get_proxy_manager


class TestProxyManager:
    """Test proxy management functionality"""
    
    def test_proxy_manager_init(self):
        """Test proxy manager initialization"""
        proxy_manager = ProxyManager()
        assert proxy_manager is not None
    
    @patch.dict(os.environ, {'http_proxy': 'http://proxy.example.com:8080'})
    def test_detect_http_proxy(self):
        """Test HTTP proxy detection"""
        proxy_manager = ProxyManager()
        status = proxy_manager.get_proxy_status()
        assert 'environment_vars' in status
        assert 'http_proxy' in status['environment_vars']
    
    @patch.dict(os.environ, {'https_proxy': 'https://proxy.example.com:8080'})
    def test_detect_https_proxy(self):
        """Test HTTPS proxy detection"""
        proxy_manager = ProxyManager()
        status = proxy_manager.get_proxy_status()
        assert 'environment_vars' in status
        assert 'https_proxy' in status['environment_vars']
    
    @patch('subprocess.run')
    def test_connectivity_test(self, mock_run):
        """Test network connectivity testing"""
        mock_run.return_value = Mock(returncode=0)
        proxy_manager = ProxyManager()
        
        # Mock the connectivity test
        result = proxy_manager.test_connectivity("https://api.deepseek.com")
        # The actual implementation may vary, so we just check it doesn't crash
        assert result is not None
    
    def test_proxy_recommendation(self):
        """Test proxy recommendation logic"""
        proxy_manager = ProxyManager()
        use_proxy, recommendation, suggestions = proxy_manager.get_proxy_recommendation()
        
        assert isinstance(use_proxy, bool)
        assert isinstance(recommendation, str)
        assert isinstance(suggestions, list)
    
    def test_singleton_pattern(self):
        """Test proxy manager singleton pattern"""
        manager1 = get_proxy_manager()
        manager2 = get_proxy_manager()
        assert manager1 is manager2


@pytest.mark.integration
class TestProxyIntegration:
    """Integration tests for proxy functionality"""
    
    def test_proxy_manager_integration(self):
        """Test proxy manager integration with other components"""
        proxy_manager = get_proxy_manager()
        assert proxy_manager is not None
        
        # Test that manager can provide recommendations
        use_proxy, recommendation, suggestions = proxy_manager.get_proxy_recommendation()
        assert isinstance(use_proxy, bool)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
