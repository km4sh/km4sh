#!/usr/bin/env python3
"""
Intelligent proxy detection and management for km
"""

import os
import subprocess
import socket
import time
import threading
from typing import Dict, Optional, Tuple, Any
from .i18n import _
from .core import print_success, print_error, print_info

class ProxyManager:
    """Handle proxy detection and configuration"""
    
    def __init__(self):
        self.proxy_env_vars = ['http_proxy', 'https_proxy', 'all_proxy', 'HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY']
        self.proxy_config = self._detect_proxy_config()
        self.proxy_test_cache = {}
        self.cache_duration = 300  # 5 minutes cache
    
    def _detect_proxy_config(self) -> Dict[str, Any]:
        """Detect current proxy configuration"""
        config = {
            'has_proxy': False,
            'proxy_urls': {},
            'no_proxy': [],
            'auto_detected': False
        }
        
        # Check environment variables
        for var in self.proxy_env_vars:
            value = os.environ.get(var)
            if value:
                config['has_proxy'] = True
                config['proxy_urls'][var.lower()] = value
        
        # Check NO_PROXY and no_proxy
        no_proxy = os.environ.get('NO_PROXY') or os.environ.get('no_proxy', '')
        if no_proxy:
            config['no_proxy'] = [host.strip() for host in no_proxy.split(',')]
        
        return config
    
    def _test_proxy_connectivity(self, proxy_url: str, timeout: int = 5) -> bool:
        """Test if proxy is working"""
        try:
            # Extract proxy host and port from URL
            if '://' in proxy_url:
                protocol, rest = proxy_url.split('://', 1)
            else:
                protocol, rest = 'http', proxy_url
            
            if '@' in rest:
                # Handle authentication: user:pass@host:port
                _, rest = rest.split('@', 1)
            
            if ':' in rest:
                host, port = rest.split(':', 1)
                port = int(port)
            else:
                host = rest
                port = 8080 if protocol == 'http' else 1080
            
            # Test connection to proxy
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            sock.close()
            
            return result == 0
            
        except (ValueError, socket.error, Exception):
            return False
    
    def _test_direct_connectivity(self, host: str = "api.deepseek.com", port: int = 443, timeout: int = 5) -> bool:
        """Test direct connectivity to target host"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            sock.close()
            return result == 0
        except (socket.error, Exception):
            return False
    
    def _is_cache_valid(self, cache_key: str) -> bool:
        """Check if cache entry is still valid"""
        if cache_key not in self.proxy_test_cache:
            return False
        
        cached_time, _ = self.proxy_test_cache[cache_key]
        return time.time() - cached_time < self.cache_duration
    
    def _get_from_cache(self, cache_key: str) -> Optional[bool]:
        """Get cached result if valid"""
        if self._is_cache_valid(cache_key):
            _, result = self.proxy_test_cache[cache_key]
            return result
        return None
    
    def _set_cache(self, cache_key: str, result: bool):
        """Set cache entry"""
        self.proxy_test_cache[cache_key] = (time.time(), result)
    
    def test_connectivity(self, force_retest: bool = False, verbose: bool = True) -> Dict[str, Any]:
        """Test proxy and direct connectivity"""
        cache_key = "connectivity_test"
        
        if not force_retest:
            cached_result = self._get_from_cache(cache_key)
            if cached_result is not None:
                return cached_result
        
        result = {
            'proxy_working': False,
            'direct_working': False,
            'recommendation': 'unknown',
            'tested_proxies': [],
            'error_details': []
        }
        
        if verbose:
            print_info(f"[*] {_('testing_connectivity')}")
        
        # Test direct connectivity first
        if verbose:
            print_info(f"[*] {_('testing_direct_connection')}")
        result['direct_working'] = self._test_direct_connectivity()
        
        if verbose:
            if result['direct_working']:
                print_success(f"[✓] {_('direct_connection_ok')}")
            else:
                print_error(f"[X] {_('direct_connection_failed')}")
        
        # Test proxy connectivity if proxies are configured
        if self.proxy_config['has_proxy']:
            if verbose:
                print_info(f"[*] {_('testing_proxy_connection')}")
            
            for var, proxy_url in self.proxy_config['proxy_urls'].items():
                if verbose:
                    print_info(f"  [*] {_('testing_proxy')}: {var}={proxy_url}")
                is_working = self._test_proxy_connectivity(proxy_url)
                result['tested_proxies'].append({
                    'var': var,
                    'url': proxy_url,
                    'working': is_working
                })
                
                if is_working:
                    result['proxy_working'] = True
                    if verbose:
                        print_success(f"  [✓] {_('proxy_working')}")
                else:
                    if verbose:
                        print_error(f"  [X] {_('proxy_not_working')}")
        
        # Determine recommendation
        if result['direct_working'] and not self.proxy_config['has_proxy']:
            result['recommendation'] = 'use_direct'
        elif result['direct_working'] and result['proxy_working']:
            result['recommendation'] = 'both_working'
        elif result['direct_working'] and not result['proxy_working']:
            result['recommendation'] = 'disable_proxy'
        elif not result['direct_working'] and result['proxy_working']:
            result['recommendation'] = 'use_proxy'
        else:
            result['recommendation'] = 'connection_issues'
        
        # Cache result
        self._set_cache(cache_key, result)
        return result
    
    def get_proxy_recommendation(self, verbose: bool = True) -> Tuple[bool, str, list]:
        """Get proxy usage recommendation"""
        connectivity = self.test_connectivity(verbose=verbose)
        recommendations = []
        use_proxy = True  # Default to current proxy settings
        
        if connectivity['recommendation'] == 'use_direct':
            use_proxy = False
            recommendations.append(_("recommend_direct_connection"))
            
        elif connectivity['recommendation'] == 'disable_proxy':
            use_proxy = False
            recommendations.extend([
                _("recommend_disable_proxy"),
                _("proxy_causing_issues"),
                _("suggest_unset_proxy")
            ])
            
        elif connectivity['recommendation'] == 'use_proxy':
            use_proxy = True
            recommendations.append(_("recommend_keep_proxy"))
            
        elif connectivity['recommendation'] == 'both_working':
            use_proxy = True  # Keep current proxy settings
            recommendations.append(_("both_connections_working"))
            
        else:  # connection_issues
            recommendations.extend([
                _("connection_issues_detected"),
                _("check_network_settings"),
                _("try_different_proxy")
            ])
        
        return use_proxy, connectivity['recommendation'], recommendations
    
    def apply_proxy_settings(self, use_proxy: bool) -> Dict[str, str]:
        """Apply proxy settings and return environment modifications"""
        env_modifications = {}
        
        if not use_proxy and self.proxy_config['has_proxy']:
            # Temporarily disable proxy
            for var in self.proxy_env_vars:
                if var.lower() in self.proxy_config['proxy_urls']:
                    env_modifications[var] = None  # Will be unset
            print_info(f"[*] {_('proxy_temporarily_disabled')}")
            
        elif use_proxy and self.proxy_config['has_proxy']:
            # Keep current proxy settings
            for var in self.proxy_env_vars:
                value = os.environ.get(var)
                if value:
                    env_modifications[var] = value
            print_info(f"[*] {_('proxy_settings_maintained')}")
        
        return env_modifications
    
    def create_proxy_aware_environment(self, use_proxy: bool = None) -> Dict[str, str]:
        """Create environment dict with appropriate proxy settings"""
        env = os.environ.copy()
        
        if use_proxy is None:
            # Auto-detect best proxy setting
            use_proxy, _, _ = self.get_proxy_recommendation()
        
        if not use_proxy:
            # Remove proxy environment variables
            for var in self.proxy_env_vars:
                env.pop(var, None)
            env.pop('NO_PROXY', None)
            env.pop('no_proxy', None)
        
        return env
    
    def get_proxy_status(self) -> Dict[str, Any]:
        """Get comprehensive proxy status"""
        return {
            'config': self.proxy_config,
            'environment_vars': {var: os.environ.get(var) for var in self.proxy_env_vars if os.environ.get(var)},
            'no_proxy': os.environ.get('NO_PROXY') or os.environ.get('no_proxy'),
            'cache_entries': len(self.proxy_test_cache),
            'last_test_time': max([cached_time for cached_time, _ in self.proxy_test_cache.values()]) if self.proxy_test_cache else None
        }

# Global instance
_proxy_manager = None

def get_proxy_manager() -> ProxyManager:
    """Get proxy manager instance"""
    global _proxy_manager
    if _proxy_manager is None:
        _proxy_manager = ProxyManager()
    return _proxy_manager

def init_proxy_manager() -> ProxyManager:
    """Initialize proxy manager"""
    global _proxy_manager
    _proxy_manager = ProxyManager()
    return _proxy_manager
