#!/usr/bin/env python3
"""
Internationalization (i18n) support for km
"""

import os
import sys
from typing import Dict, Any

class I18n:
    """Internationalization handler"""
    
    def __init__(self, locale: str = None):
        self.locale = locale or self._detect_locale()
        self.messages = self._load_messages()
    
    def _detect_locale(self) -> str:
        """Detect system locale"""
        # Check environment variables
        locale = (
            os.getenv('KM_LANG') or 
            os.getenv('LANG', '').split('.')[0] or
            os.getenv('LC_ALL', '').split('.')[0] or
            'en_US'
        )
        
        # Normalize locale
        if locale.startswith('zh'):
            return 'zh_CN'
        elif locale.startswith('en'):
            return 'en_US'
        else:
            return 'en_US'  # Default to English
    
    def _load_messages(self) -> Dict[str, Any]:
        """Load localized messages"""
        try:
            if self.locale == 'zh_CN':
                from .locales.zh_CN import MESSAGES
            elif self.locale == 'en_US':
                from .locales.en_US import MESSAGES
            else:
                from .locales.en_US import MESSAGES  # Fallback
            return MESSAGES
        except ImportError:
            # Fallback to English if locale not found
            from .locales.en_US import MESSAGES
            return MESSAGES
    
    def get(self, key: str, default: str = None) -> str:
        """Get localized message"""
        return self.messages.get(key, default or key)
    
    def format(self, key: str, *args, **kwargs) -> str:
        """Get and format localized message"""
        message = self.get(key)
        if args or kwargs:
            return message.format(*args, **kwargs)
        return message

# Global i18n instance
_i18n = None

def init_i18n(locale: str = None) -> I18n:
    """Initialize i18n with specified locale"""
    global _i18n
    _i18n = I18n(locale)
    return _i18n

def get_i18n() -> I18n:
    """Get current i18n instance"""
    global _i18n
    if _i18n is None:
        _i18n = I18n()
    return _i18n

def get_current_locale() -> str:
    """Get current locale"""
    return get_i18n().locale

def _(key: str, *args, **kwargs) -> str:
    """Shorthand for getting localized message"""
    return get_i18n().format(key, *args, **kwargs)
