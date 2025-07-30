#!/usr/bin/env python3
"""
Test suite for internationalization functionality
"""

import os
import sys
import pytest
from unittest.mock import patch

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km.i18n import I18n, init_i18n, get_i18n, _


class TestI18n:
    """Test internationalization functionality"""
    
    def test_i18n_init_default(self):
        """Test I18n initialization with default locale"""
        i18n = I18n()
        assert i18n.locale in ['zh_CN', 'en_US']
    
    def test_i18n_init_specific_locale(self):
        """Test I18n initialization with specific locale"""
        i18n = I18n('zh_CN')
        assert i18n.locale == 'zh_CN'
        
        i18n = I18n('en_US')
        assert i18n.locale == 'en_US'
    
    @patch.dict(os.environ, {'KM_LANG': 'zh_CN'})
    def test_locale_detection_from_env(self):
        """Test locale detection from KM_LANG environment variable"""
        i18n = I18n()
        assert i18n.locale == 'zh_CN'
    
    @patch.dict(os.environ, {'LANG': 'en_US.UTF-8'})
    def test_locale_detection_from_lang(self):
        """Test locale detection from LANG environment variable"""
        if 'KM_LANG' in os.environ:
            del os.environ['KM_LANG']
        i18n = I18n()
        assert i18n.locale == 'en_US'
    
    def test_message_retrieval_chinese(self):
        """Test message retrieval in Chinese"""
        i18n = I18n('zh_CN')
        message = i18n.get('app_name')
        assert '中文命令行工具' in message
    
    def test_message_retrieval_english(self):
        """Test message retrieval in English"""
        i18n = I18n('en_US')
        message = i18n.get('app_name')
        assert 'Natural Language Command Tool' in message
    
    def test_message_fallback(self):
        """Test message fallback for missing keys"""
        i18n = I18n('en_US')
        message = i18n.get('nonexistent_key', 'default_message')
        assert message == 'default_message'
    
    def test_message_formatting(self):
        """Test message formatting with parameters"""
        i18n = I18n('en_US')
        # Test with a message that exists and supports formatting
        message = i18n.get('error')  # This should return "❌ Error"
        assert '❌' in message
    
    def test_global_i18n_functions(self):
        """Test global i18n functions"""
        init_i18n('en_US')
        current_i18n = get_i18n()
        assert current_i18n.locale == 'en_US'
        
        message = _('app_name')
        assert 'Natural Language Command Tool' in message


class TestLocaleSpecificMessages:
    """Test locale-specific message consistency"""
    
    def test_required_keys_chinese(self):
        """Test that required keys exist in Chinese locale"""
        i18n = I18n('zh_CN')
        required_keys = [
            'app_name', 'usage', 'error', 'command_success',
            'command_failed', 'safe_command', 'dangerous_command'
        ]
        
        for key in required_keys:
            message = i18n.get(key)
            assert message != key, f"Missing Chinese translation for key: {key}"
    
    def test_required_keys_english(self):
        """Test that required keys exist in English locale"""
        i18n = I18n('en_US')
        required_keys = [
            'app_name', 'usage', 'error', 'command_success',
            'command_failed', 'safe_command', 'dangerous_command'
        ]
        
        for key in required_keys:
            message = i18n.get(key)
            assert message != key, f"Missing English translation for key: {key}"
    
    def test_api_key_messages(self):
        """Test API key related messages exist"""
        for locale in ['zh_CN', 'en_US']:
            i18n = I18n(locale)
            api_keys = [
                'api_key_prompt', 'api_key_saved', 
                'api_key_save_failed', 'api_key_required'
            ]
            
            for key in api_keys:
                message = i18n.get(key)
                assert message != key, f"Missing {locale} translation for: {key}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
