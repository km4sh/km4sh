#!/usr/bin/env python3
"""
Test the new configuration management features
"""

import pytest
import os
import sys
import tempfile
import json
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

# Import our modules
from km.personalization import PersonalizationManager
from km.config_manager import ConfigManager, check_and_prompt_api_key


class TestConfigurationFeatures:
    """Test the new configuration management features"""
    
    def setup_method(self):
        """Setup test environment"""
        self.temp_dir = tempfile.mkdtemp()
        self.config_path = Path(self.temp_dir) / 'personalization.json'
        
    def test_personalization_manager_api_config(self):
        """Test PersonalizationManager API configuration methods"""
        # Create test config
        config = {
            'version': '1.1',
            'api_config': {
                'provider': 'deepseek',
                'api_keys': {
                    'deepseek': 'test-deepseek-key',
                    'volcengine': 'test-volcengine-key'
                },
                'custom_base_urls': {
                    'deepseek': 'https://api.deepseek.com',
                    'volcengine': 'https://ark.cn-beijing.volces.com/api/v3'
                },
                'models': {
                    'deepseek': 'deepseek-chat',
                    'volcengine': 'doubao-seed-1-6-flash-250715' 
                }
            }
        }
        
        # Mock the config file location
        with patch.object(PersonalizationManager, '__init__', lambda self: None):
            pm = PersonalizationManager()
            pm.config = config
            pm.config_file = self.config_path
            
            # Test get_api_provider
            assert pm.get_api_provider() == 'deepseek'
            
            # Test get_api_key
            assert pm.get_api_key('deepseek') == 'test-deepseek-key'
            assert pm.get_api_key('volcengine') == 'test-volcengine-key'
            
            # Test has_valid_api_key
            assert pm.has_valid_api_key('deepseek') == True
            assert pm.has_valid_api_key('volcengine') == True
            
            # Test get_api_base_url
            assert pm.get_api_base_url('deepseek') == 'https://api.deepseek.com'
            assert pm.get_api_base_url('volcengine') == 'https://ark.cn-beijing.volces.com/api/v3'
            
            # Test get_api_model
            assert pm.get_api_model('deepseek') == 'deepseek-chat'
            assert pm.get_api_model('volcengine') == 'doubao-seed-1-6-flash-250715'
            
            # Test set_api_provider
            pm.set_api_provider('volcengine')
            assert pm.get_api_provider() == 'volcengine'
            
            # Test get_all_providers_status
            status = pm.get_all_providers_status()
            assert len(status) == 2
            assert status['deepseek']['has_key'] == True
            assert status['volcengine']['has_key'] == True
            assert status['volcengine']['is_current'] == True
            
    def test_config_manager_initialization(self):
        """Test ConfigManager can be initialized"""
        with patch.object(PersonalizationManager, '__init__', lambda self: None):
            config_manager = ConfigManager()
            assert config_manager.pm is not None
            
    def test_check_and_prompt_api_key_with_existing_key(self):
        """Test check_and_prompt_api_key when keys already exist"""
        with patch.object(PersonalizationManager, '__init__', lambda self: None):
            pm = PersonalizationManager()
            pm.config = {
                'api_config': {
                    'provider': 'deepseek',
                    'api_keys': {
                        'deepseek': 'existing-key',
                        'volcengine': ''
                    }
                }
            }
            
            # Mock methods
            pm.get_api_provider = MagicMock(return_value='deepseek')
            pm.has_valid_api_key = MagicMock(return_value=True)
            pm.get_api_key = MagicMock(return_value='existing-key')
            
            # Should return existing key
            result = check_and_prompt_api_key(pm)
            assert result == 'existing-key'
            
    def test_version_upgrade(self):
        """Test that old config files are upgraded to new format"""
        # Create old format config
        old_config = {
            'version': '1.0',
            'api_key': 'old-format-key',
            'user_preferences': {}
        }
        
        with patch.object(PersonalizationManager, '__init__', lambda self: None):
            pm = PersonalizationManager()
            pm.config = old_config
            
            # The new format should have api_config
            default_config = {
                'version': '1.1',
                'api_config': {
                    'provider': 'deepseek',
                    'api_keys': {
                        'deepseek': '',
                        'volcengine': ''
                    }
                }
            }
            
            # Simulate config merge
            merged = pm._merge_configs(default_config, old_config)
            
            # Should have new structure but preserve old data
            assert 'api_config' in merged
            assert merged['version'] == '1.0'  # User version preserved
            assert merged.get('api_key') == 'old-format-key'  # Old key preserved


if __name__ == "__main__":
    pytest.main([__file__])
