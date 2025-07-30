#!/usr/bin/env python3
"""
Functional tests for km command line tool
End-to-end testing of the complete application
"""

import os
import sys
import subprocess
import tempfile
import pytest
from pathlib import Path

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))


class TestKMFunctional:
    """Functional tests for km tool"""
    
    def setup_method(self):
        """Setup test environment"""
        self.project_root = Path(__file__).parent.parent
        self.km_script = self.project_root / "km.py"
    
    def test_help_display(self):
        """Test help message display"""
        result = subprocess.run(
            [sys.executable, str(self.km_script)],
            capture_output=True,
            text=True,
            cwd=self.project_root
        )
        
        # Should show usage information when no arguments provided
        assert "Usage:" in result.stdout or "Natural Language Command Tool" in result.stdout
    
    def test_import_functionality(self):
        """Test that all modules can be imported correctly"""
        import_tests = [
            "import sys; sys.path.insert(0, 'src'); import km.core",
            "import sys; sys.path.insert(0, 'src'); import km.i18n", 
            "import sys; sys.path.insert(0, 'src'); import km.platform",
            "import sys; sys.path.insert(0, 'src'); import km.personalization",
            "import sys; sys.path.insert(0, 'src'); import km.proxy",
            "import sys; sys.path.insert(0, 'src'); import km.privileges",
        ]
        
        for import_test in import_tests:
            result = subprocess.run(
                [sys.executable, "-c", import_test],
                capture_output=True,
                text=True,
                cwd=self.project_root
            )
            assert result.returncode == 0, f"Import failed: {import_test}"
    
    @pytest.mark.skipif(not os.environ.get('API_KEY'), reason="No API key available")
    def test_command_generation_flow(self):
        """Test the complete command generation flow (requires API key)"""
        # This test requires a real API key and would make actual API calls
        # Skip in CI unless API key is provided
        result = subprocess.run(
            [sys.executable, str(self.km_script), "echo hello world"],
            input="n\n",  # Don't execute the command
            capture_output=True,
            text=True,
            timeout=30,
            cwd=self.project_root
        )
        
        # Should get through the flow without crashing
        assert result.returncode in [0, 1]  # 0 for success, 1 for user cancellation
    
    def test_internationalization_detection(self):
        """Test that internationalization works"""
        # Test Chinese locale
        env = os.environ.copy()
        env['KM_LANG'] = 'zh_CN'
        
        result = subprocess.run(
            [sys.executable, str(self.km_script)],
            capture_output=True,
            text=True,
            env=env,
            cwd=self.project_root
        )
        
        # Should show Chinese text
        assert "中文命令行工具" in result.stdout or result.returncode == 1
    
    def test_platform_detection(self):
        """Test that platform detection works"""
        test_script = """
import sys
sys.path.insert(0, 'src')
from km.platform import get_platform
platform = get_platform()
print(f"System: {platform.system}")
print(f"Shell: {platform.shell_type}")
"""
        
        result = subprocess.run(
            [sys.executable, "-c", test_script],
            capture_output=True,
            text=True,
            cwd=self.project_root
        )
        
        assert result.returncode == 0
        assert "System:" in result.stdout
        assert "Shell:" in result.stdout


class TestKMErrorHandling:
    """Test error handling in various scenarios"""
    
    def setup_method(self):
        """Setup test environment"""
        self.project_root = Path(__file__).parent.parent
        self.km_script = self.project_root / "km.py"
    
    def test_no_api_key_handling(self):
        """Test behavior when no API key is available"""
        env = os.environ.copy()
        # Remove API key environment variables
        for key in ['API_KEY', 'DEEPSEEK_API_KEY']:
            env.pop(key, None)
        
        result = subprocess.run(
            [sys.executable, str(self.km_script), "test command"],
            input="\n",  # Empty input for API key prompt
            capture_output=True,
            text=True,
            env=env,
            timeout=10,
            cwd=self.project_root
        )
        
        # Should handle missing API key gracefully
        assert result.returncode != 0  # Should exit with error
        assert "API key" in result.stdout or "API key" in result.stderr


if __name__ == "__main__":
    pytest.main([__file__, "-v"])