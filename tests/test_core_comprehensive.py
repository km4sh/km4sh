#!/usr/bin/env python3
"""
Comprehensive test suite for km core functionality
"""

import os
import sys
import pytest
from unittest.mock import Mock, patch, MagicMock

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km.core import (
    check_and_get_api_key,
    init_client,
    query_api,
    analyze_command,
    check_command_safety,
    execute_command,
    get_system_prompt,
    APIProvider,
    get_api_provider,
    get_api_key_for_provider
)
from km.i18n import init_i18n


class TestAPIKeyManagement:
    """Test API key management functionality"""
    
    @patch('km.personalization.PersonalizationManager')
    @patch('builtins.input', return_value='test-key')
    def test_get_api_key_from_env(self, mock_input, mock_pm_class):
        """Test getting API key from environment variable"""
        # Mock PersonalizationManager instance
        mock_pm = Mock()
        mock_pm.get_api_key.return_value = None
        mock_pm.get_api_provider.return_value = 'deepseek'
        mock_pm.has_valid_api_key.return_value = False  # Force env var usage  
        mock_pm_class.return_value = mock_pm
        
        with patch.dict(os.environ, {'API_KEY': 'test-key'}, clear=True):
            api_key, provider = check_and_get_api_key()
            assert api_key == 'test-key'
            assert provider == APIProvider.DEEPSEEK
    
    @patch('km.personalization.PersonalizationManager')
    @patch('builtins.input', return_value='deepseek-key')
    def test_get_api_key_backward_compatibility(self, mock_input, mock_pm_class):
        """Test backward compatibility with DEEPSEEK_API_KEY"""
        # Mock PersonalizationManager instance
        mock_pm = Mock()
        mock_pm.get_api_key.return_value = None
        mock_pm.get_api_provider.return_value = 'deepseek'
        mock_pm.has_valid_api_key.return_value = False
        mock_pm_class.return_value = mock_pm
        
        with patch.dict(os.environ, {'DEEPSEEK_API_KEY': 'deepseek-key'}, clear=True):
            api_key, provider = check_and_get_api_key()
            assert api_key == 'deepseek-key'
            assert provider == APIProvider.DEEPSEEK

    @patch('km.personalization.PersonalizationManager')
    @patch('builtins.input', return_value='volcengine-key')
    def test_get_volcengine_api_key(self, mock_input, mock_pm_class):
        """Test getting Volcengine API key"""
        # Mock PersonalizationManager instance
        mock_pm = Mock()
        mock_pm.get_api_key.return_value = None
        mock_pm.get_api_provider.return_value = 'deepseek'
        mock_pm.has_valid_api_key.return_value = False
        mock_pm_class.return_value = mock_pm
        
        with patch.dict(os.environ, {'ARK_API_KEY': 'volcengine-key'}, clear=True):
            api_key, provider = check_and_get_api_key()
            assert api_key == 'volcengine-key'
            assert provider == APIProvider.VOLCENGINE

    @patch('km.personalization.PersonalizationManager')
    @patch('km.config_manager.check_and_prompt_api_key')
    @patch('builtins.input')
    def test_prompt_for_api_key(self, mock_input, mock_check_prompt, mock_pm_class):
        """Test prompting user for API key when not found"""        
        # Mock PersonalizationManager instance
        mock_pm = Mock()
        mock_pm.get_api_key.return_value = None
        mock_pm.get_api_provider.return_value = 'deepseek'
        mock_pm.has_valid_api_key.return_value = False
        mock_pm.save_api_key.return_value = True
        mock_pm_class.return_value = mock_pm
        
        # Mock the prompt function to return a key
        mock_check_prompt.return_value = 'user-input-key'
        mock_input.return_value = 'user-input-key'
        
        with patch.dict(os.environ, {}, clear=True):
            api_key, provider = check_and_get_api_key()
            assert api_key == 'user-input-key'
            assert provider == APIProvider.DEEPSEEK  # Default provider
            mock_check_prompt.assert_called_once_with(mock_pm)
class TestAPIProviders:
    """Test multiple API provider support"""

    @patch('km.personalization.PersonalizationManager')  
    def test_get_api_provider_volcengine(self, mock_pm_class):
        """Test Volcengine provider detection"""
        # Mock PersonalizationManager to return volcengine as provider
        mock_pm = Mock()
        mock_pm.get_api_provider.return_value = 'volcengine'
        mock_pm.has_valid_api_key.return_value = True
        mock_pm_class.return_value = mock_pm
        
        with patch.dict(os.environ, {'ARK_API_KEY': 'test-key'}, clear=True):
            provider = get_api_provider()
            assert provider == APIProvider.VOLCENGINE

    @patch('km.personalization.PersonalizationManager')
    def test_get_api_provider_deepseek(self, mock_pm_class):
        """Test DeepSeek provider detection"""  
        # Mock PersonalizationManager to return deepseek as provider
        mock_pm = Mock()
        mock_pm.get_api_provider.return_value = 'deepseek'
        mock_pm.has_valid_api_key.return_value = True
        mock_pm_class.return_value = mock_pm
        
        with patch.dict(os.environ, {'API_KEY': 'test-key'}, clear=True):
            provider = get_api_provider()
            assert provider == APIProvider.DEEPSEEK

    @patch('km.personalization.PersonalizationManager')
    def test_get_api_provider_default(self, mock_pm_class):
        """Test default provider when no keys found"""
        # Mock PersonalizationManager to return default, but no valid key
        mock_pm = Mock()
        mock_pm.get_api_provider.return_value = 'deepseek'
        mock_pm.has_valid_api_key.return_value = False  # No valid key in config
        mock_pm_class.return_value = mock_pm
        
        with patch.dict(os.environ, {}, clear=True):
            provider = get_api_provider()
            assert provider == APIProvider.DEEPSEEK  # Default
    
    def test_get_api_key_for_volcengine(self):
        """Test getting API key for Volcengine provider"""
        with patch.dict(os.environ, {'ARK_API_KEY': 'ark-key'}, clear=True):
            api_key = get_api_key_for_provider(APIProvider.VOLCENGINE)
            assert api_key == 'ark-key'
    
    def test_get_api_key_for_deepseek(self):
        """Test getting API key for DeepSeek provider"""
        with patch.dict(os.environ, {'API_KEY': 'deepseek-key'}, clear=True):
            api_key = get_api_key_for_provider(APIProvider.DEEPSEEK)
            assert api_key == 'deepseek-key'


class TestCommandAnalysis:
    """Test command analysis functionality"""
    
    def test_analyze_find_command(self):
        """Test analysis of find commands"""
        result = analyze_command("find . -type f -name '*.py'")
        assert "Find files" in result
    
    def test_analyze_list_command(self):
        """Test analysis of list commands"""
        result = analyze_command("ls -la")
        assert "List files" in result
    
    def test_analyze_delete_command(self):
        """Test analysis of delete commands"""
        result = analyze_command("rm -rf /tmp/test")
        assert "delete" in result.lower()
    
    def test_analyze_empty_command(self):
        """Test analysis of empty command"""
        result = analyze_command("")
        assert "analyze" in result.lower()


class TestCommandSafety:
    """Test command safety checking"""
    
    def test_safe_command(self):
        """Test safe command detection"""
        is_safe, message = check_command_safety("echo hello")
        assert is_safe is True
        assert "safe" in message.lower()
    
    def test_dangerous_rm_command(self):
        """Test dangerous rm command detection"""
        # Test with platform-appropriate dangerous command
        import platform
        if platform.system().lower() == 'windows':
            # Test Windows dangerous command
            is_safe, message = check_command_safety("format c:")
            assert is_safe is False
        else:
            # Test Unix dangerous command  
            is_safe, message = check_command_safety("rm -rf /")
            assert is_safe is False
        assert "warning" in message.lower() or "dangerous" in message.lower()
    
    def test_dangerous_format_command(self):
        """Test dangerous format command detection"""
        is_safe, message = check_command_safety("format c:")
        assert is_safe is False
    
    def test_empty_command_safety(self):
        """Test empty command safety check"""
        is_safe, message = check_command_safety("")
        assert is_safe is False
        assert "empty" in message.lower()


class TestSystemPrompt:
    """Test system prompt generation"""
    
    def test_get_system_prompt_chinese(self):
        """Test Chinese system prompt generation"""
        # Initialize i18n for Chinese
        init_i18n("zh_CN")
        prompt = get_system_prompt("zh_CN")
        assert "跨平台shell命令专家" in prompt
        assert "中文指令" in prompt
    
    def test_get_system_prompt_english(self):
        """Test English system prompt generation"""
        # Initialize i18n for English
        init_i18n("en_US")
        prompt = get_system_prompt("en_US")
        assert "shell command expert" in prompt
        assert "natural language" in prompt


class TestClientInitialization:
    """Test OpenAI client initialization"""
    
    @patch('km.core.OpenAI')
    @patch('km.core.check_and_get_api_key')
    def test_init_client_success(self, mock_get_key, mock_openai):
        """Test successful client initialization"""
        mock_get_key.return_value = ('test-key', APIProvider.DEEPSEEK)
        mock_client = Mock()
        mock_openai.return_value = mock_client
        
        client, provider = init_client()
        assert client == mock_client
        assert provider == APIProvider.DEEPSEEK
        mock_openai.assert_called_once()
    
    @patch('km.core.check_and_get_api_key')
    def test_init_client_no_api_key(self, mock_get_key):
        """Test client initialization without API key"""
        mock_get_key.return_value = (None, APIProvider.DEEPSEEK)
        
        client, provider = init_client()
        assert client is None
        assert provider is None


@pytest.mark.integration
class TestIntegration:
    """Integration tests"""
    
    @patch('km.core.get_platform')
    def test_execute_command_integration(self, mock_platform):
        """Test command execution integration"""
        mock_platform_obj = Mock()
        mock_platform_obj.execute_command.return_value = Mock(returncode=0)
        mock_platform.return_value = mock_platform_obj
        
        result = execute_command("echo test")
        assert result is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
