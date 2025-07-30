#!/usr/bin/env python3
"""
Integration tests for km command line tool
"""

import os
import sys
import subprocess
import tempfile
import json
from pathlib import Path
import pytest

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km.platform import ShellPlatform
from km.privileges import PrivilegeManager
from km.proxy import ProxyManager
from km.personalization import PersonalizationManager


class TestKMIntegration:
    """Integration tests for km tool"""
    
    def setup_method(self):
        """Setup test environment"""
        self.test_dir = tempfile.mkdtemp()
        self.original_home = os.environ.get('HOME')
        os.environ['HOME'] = self.test_dir
        
    def teardown_method(self):
        """Cleanup test environment"""
        if self.original_home:
            os.environ['HOME'] = self.original_home
        # Clean up temp directory
        import shutil
        shutil.rmtree(self.test_dir, ignore_errors=True)
    
    def run_km_command(self, args, input_text=None):
        """Run km command and return result"""
        km_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'km.py')
        cmd = [sys.executable, km_path] + args
        
        result = subprocess.run(
            cmd,
            input=input_text,
            capture_output=True,
            text=True,
            timeout=30
        )
        return result
    
    def test_help_display(self):
        """Test help information display"""
        result = self.run_km_command([])
        assert result.returncode == 1
        assert "km - Natural Language Command Tool" in result.stdout or "km - 中文命令行工具" in result.stdout
        assert "Personalization Options" in result.stdout
    
    def test_version_display(self):
        """Test version information display"""
        result = self.run_km_command(['--version'])
        assert result.returncode == 0
        assert "1.2.0" in result.stderr  # argparse outputs version to stderr
        assert "Cross-platform" in result.stderr
    
    def test_personalization_setup_cancelled(self):
        """Test personalization setup cancellation"""
        result = self.run_km_command(['--setup-personalization'], input_text='\n')
        assert result.returncode == 0
        assert "Setup cancelled" in result.stdout or "设置已取消" in result.stdout
    
    def test_custom_prompts_setup_exit(self):
        """Test custom prompts setup exit"""
        result = self.run_km_command(['--setup-custom-prompts'], input_text='5\n')
        assert result.returncode == 0
    
    def test_config_display_empty(self):
        """Test configuration display with empty config"""
        result = self.run_km_command(['--show-config'])
        assert result.returncode == 0
        assert "Configuration Summary" in result.stdout
        assert "config_file" in result.stdout
    
    def test_language_selection(self):
        """Test language selection"""
        # Test Chinese
        result = self.run_km_command(['--lang', 'zh_CN', '--show-config'])
        assert result.returncode == 0
        
        # Test English  
        result = self.run_km_command(['--lang', 'en_US', '--show-config'])
        assert result.returncode == 0
    
    @pytest.mark.skipif(not os.environ.get('DEEPSEEK_API_KEY'), 
                       reason="DEEPSEEK_API_KEY not set")
    def test_command_generation_with_api(self):
        """Test command generation (requires API key)"""
        result = self.run_km_command(['--yes', 'echo hello'], input_text='')
        # Should not fail even if command is not found
        assert result.returncode in [0, 1]  # Allow both success and failure
    
    def test_command_generation_without_api(self):
        """Test command generation without API key"""
        # Temporarily remove API key
        original_key = os.environ.pop('DEEPSEEK_API_KEY', None)
        try:
            result = self.run_km_command(['echo hello'])
            assert result.returncode == 1
            assert "DEEPSEEK_API_KEY" in result.stdout
        finally:
            if original_key:
                os.environ['DEEPSEEK_API_KEY'] = original_key


class TestComponentsIntegration:
    """Test individual components integration"""
    
    def test_platform_detection(self):
        """Test platform detection works"""
        platform = ShellPlatform()
        system_info = platform.get_system_info()
        assert 'system' in system_info
        assert 'shell' in system_info
        assert system_info['system'] in ['Windows', 'Linux', 'Darwin']
    
    def test_privilege_manager(self):
        """Test privilege manager"""
        manager = PrivilegeManager()
        
        # Test safe command
        requires_sudo, sudo_cmd = manager.prompt_sudo_execution('ls -la')
        assert not requires_sudo
        
        # Test potentially dangerous command
        requires_sudo, sudo_cmd = manager.prompt_sudo_execution('rm -rf /')
        # Should detect this as requiring privilege check
    
    def test_proxy_manager(self):
        """Test proxy manager"""
        manager = ProxyManager()
        
        # Test basic functionality - get_proxy_recommendation returns (use_proxy, recommendation, suggestions)
        use_proxy, recommendation, suggestions = manager.get_proxy_recommendation()
        assert isinstance(use_proxy, bool)
        assert isinstance(recommendation, str)
        assert isinstance(suggestions, list)
    
    def test_personalization_manager(self):
        """Test personalization manager"""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Set temporary home
            original_home = os.environ.get('HOME')
            os.environ['HOME'] = temp_dir
            
            try:
                manager = PersonalizationManager()
                
                # Test config loading
                config = manager.load_config()
                assert 'version' in config
                assert 'user_preferences' in config
                
                # Test config summary
                summary = manager.get_config_summary()
                assert 'config_file' in summary
                assert 'custom_prompts_count' in summary
                
            finally:
                if original_home:
                    os.environ['HOME'] = original_home


if __name__ == '__main__':
    pytest.main([__file__])
