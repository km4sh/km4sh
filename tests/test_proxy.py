#!/usr/bin/env python3
"""
Test suite for proxy management functionality
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from km import get_proxy_manager, init_proxy_manager, init_i18n, _

def test_proxy_detection():
    """Test proxy configuration detection"""
    print("🌐 Testing proxy detection")
    print("-" * 40)
    
    proxy_manager = init_proxy_manager()
    status = proxy_manager.get_proxy_status()
    
    print(f"✅ Has proxy configured: {status['config']['has_proxy']}")
    print(f"✅ Proxy URLs: {status['config']['proxy_urls']}")
    print(f"✅ NO_PROXY setting: {status['no_proxy'] or 'None'}")
    print(f"✅ Environment vars: {list(status['environment_vars'].keys())}")
    
    if status['environment_vars']:
        for var, value in status['environment_vars'].items():
            print(f"   {var}: {value}")
    
    print()

def test_connectivity_testing():
    """Test connectivity testing functionality"""
    print("🔗 Testing connectivity")
    print("-" * 40)
    
    proxy_manager = get_proxy_manager()
    
    print("Testing connectivity (this may take a few seconds)...")
    connectivity = proxy_manager.test_connectivity(force_retest=True)
    
    print(f"✅ Direct connection: {'Working' if connectivity['direct_working'] else 'Failed'}")
    print(f"✅ Proxy connection: {'Working' if connectivity['proxy_working'] else 'Failed'}")
    print(f"✅ Recommendation: {connectivity['recommendation']}")
    
    if connectivity['tested_proxies']:
        print("✅ Tested proxies:")
        for proxy in connectivity['tested_proxies']:
            status = "Working" if proxy['working'] else "Failed"
            print(f"   {proxy['var']}: {status}")
    
    print()

def test_proxy_recommendations():
    """Test proxy usage recommendations"""
    print("💡 Testing proxy recommendations")
    print("-" * 40)
    
    proxy_manager = get_proxy_manager()
    use_proxy, recommendation, suggestions = proxy_manager.get_proxy_recommendation()
    
    print(f"✅ Use proxy: {use_proxy}")
    print(f"✅ Recommendation: {recommendation}")
    print("✅ Suggestions:")
    for suggestion in suggestions:
        print(f"   • {suggestion}")
    
    print()

def test_environment_creation():
    """Test proxy-aware environment creation"""
    print("🔧 Testing environment creation")
    print("-" * 40)
    
    proxy_manager = get_proxy_manager()
    
    # Test with proxy
    env_with_proxy = proxy_manager.create_proxy_aware_environment(use_proxy=True)
    proxy_vars_with = [var for var in proxy_manager.proxy_env_vars if var in env_with_proxy]
    
    # Test without proxy
    env_without_proxy = proxy_manager.create_proxy_aware_environment(use_proxy=False)
    proxy_vars_without = [var for var in proxy_manager.proxy_env_vars if var in env_without_proxy]
    
    print(f"✅ Environment with proxy: {len(proxy_vars_with)} proxy vars")
    print(f"✅ Environment without proxy: {len(proxy_vars_without)} proxy vars")
    
    print()

def test_multilingual_proxy_messages():
    """Test proxy messages in multiple languages"""
    print("🌍 Testing multilingual proxy messages")
    print("-" * 40)
    
    for lang in ['zh_CN', 'en_US']:
        init_i18n(lang)
        print(f"Testing with {lang}:")
        
        # Test proxy-related messages
        messages_to_test = [
            "testing_connectivity",
            "direct_connection_ok", 
            "proxy_working",
            "recommend_direct_connection",
            "proxy_auto_detection"
        ]
        
        for msg_key in messages_to_test:
            try:
                message = _(msg_key)
                status = "✅" if message != msg_key else "❌"
                print(f"  {status} {msg_key}: {message}")
            except:
                print(f"  ❌ {msg_key}: Missing translation")
        print()

def test_cache_functionality():
    """Test connectivity result caching"""
    print("⏰ Testing cache functionality")
    print("-" * 40)
    
    proxy_manager = get_proxy_manager()
    
    # First test (should test connectivity)
    start_time = __import__('time').time()
    result1 = proxy_manager.test_connectivity(force_retest=True)
    time1 = __import__('time').time() - start_time
    
    # Second test (should use cache)
    start_time = __import__('time').time()
    result2 = proxy_manager.test_connectivity(force_retest=False)
    time2 = __import__('time').time() - start_time
    
    print(f"✅ First test took: {time1:.2f}s")
    print(f"✅ Cached test took: {time2:.2f}s")
    print(f"✅ Results match: {result1['recommendation'] == result2['recommendation']}")
    print(f"✅ Cache entries: {len(proxy_manager.proxy_test_cache)}")
    
    print()

def main():
    """Run all tests"""
    print("🧪 km Proxy Management Test Suite")
    print("=" * 60)
    print()
    
    test_proxy_detection()
    test_connectivity_testing()
    test_proxy_recommendations()
    test_environment_creation()
    test_multilingual_proxy_messages()
    test_cache_functionality()
    
    print("🎉 All proxy management tests completed!")

if __name__ == "__main__":
    main()
