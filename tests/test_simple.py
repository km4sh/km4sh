#!/usr/bin/env python3
"""
Simple test to verify test setup works
"""

import os
import sys
import pytest
from unittest.mock import Mock, patch

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

def test_simple():
    """Simple test to verify pytest works"""
    assert 1 + 1 == 2

def test_imports():
    """Test that basic imports work"""
    try:
        from km.i18n import _
        from km.platform import get_platform
        assert True
    except ImportError as e:
        pytest.fail(f"Import failed: {e}")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
