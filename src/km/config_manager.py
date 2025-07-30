#!/usr/bin/env python3
"""
Configuration management for km4sh
"""

import getpass
from typing import Optional, Dict, Any
from .personalization import PersonalizationManager
from .i18n import _
from .core import init_client


class ConfigManager:
    """Handle interactive configuration management"""
    
    def __init__(self):
        self.pm = PersonalizationManager()
    
    def show_main_menu(self):
        """显示主配置菜单"""
        while True:
            print(f"\n{_('config_menu_title')}")
            print("=" * 40)
            
            options = _('config_options')
            for i, option in enumerate(options, 1):
                print(f"{i}. {option}")
            
            choice = input(f"\n{_('enter_choice')}: ").strip()
            
            if choice == '1':
                self.show_api_provider_menu()
            elif choice == '2':
                self.show_personalization_menu()
            elif choice == '3':
                self.show_current_config()
            elif choice == '4':
                self.test_api_connection()
            elif choice == '5':
                print(_('operation_cancelled'))
                break
            else:
                print(_('invalid_choice'))
    
    def show_api_provider_menu(self):
        """显示API提供商配置菜单"""
        while True:
            print(f"\n{_('api_provider_menu')}")
            print("=" * 40)
            
            # 显示当前状态
            current_provider = self.pm.get_api_provider()
            providers_status = self.pm.get_all_providers_status()
            
            print(f"{_('current_provider')}: {_('provider_' + current_provider)}")
            print()
            
            # 显示所有提供商状态
            provider_names = ['deepseek', 'volcengine']
            for i, provider in enumerate(provider_names, 1):
                status = providers_status[provider]
                status_text = _('configured') if status['has_key'] else _('not_configured')
                current_mark = "★ " if status['is_current'] else "  "
                provider_display = _('provider_' + provider)
                print(f"{current_mark}{i}. {provider_display} ({status_text})")
            
            print(f"  3. {_('available_providers')[2]}")  # Back to main menu
            
            choice = input(f"\n{_('enter_choice')}: ").strip()
            
            if choice == '1':
                self.configure_provider('deepseek')
            elif choice == '2':
                self.configure_provider('volcengine')
            elif choice == '3':
                break
            else:
                print(_('invalid_choice'))
    
    def configure_provider(self, provider: str):
        """配置指定的API提供商"""
        provider_display = _('provider_' + provider)
        print(f"\n🔧 {_('api_provider_config')}: {provider_display}")
        print("=" * 40)
        
        # 显示当前状态
        current_key = self.pm.get_api_key(provider)
        has_key = self.pm.has_valid_api_key(provider)
        
        print(f"{_('api_key_status')}: {_('configured') if has_key else _('not_configured')}")
        if has_key:
            masked_key = current_key[:8] + "..." + current_key[-4:] if len(current_key) > 12 else "***"
            print(f"API Key: {masked_key}")
        
        print(f"{_('base_url')}: {self.pm.get_api_base_url(provider)}")
        print(f"{_('model_name')}: {self.pm.get_api_model(provider)}")
        
        print(f"\n{_('provider_options')}:")
        print(f"1. {_('set_update_api_key')}")
        if has_key:
            print(f"2. {_('delete_api_key')}")
            print(f"3. {_('set_as_current_provider')}")
            print(f"4. {_('test_connection')}")
            print(f"5. {_('back_to_menu')}")
        else:
            print(f"2. {_('back_to_menu')}")
        
        choice = input(f"\n{_('enter_choice')}: ").strip()
        
        if choice == '1':
            self.set_api_key(provider)
        elif choice == '2' and has_key:
            self.remove_api_key(provider)
        elif choice == '3' and has_key:
            self.set_current_provider(provider)
        elif choice == '4' and has_key:
            self.test_provider_connection(provider)
        elif (choice == '2' and not has_key) or (choice == '5' and has_key):
            return
        else:
            print(_('invalid_choice'))
    
    def set_api_key(self, provider: str):
        """设置API密钥"""
        print(f"\n{_('enter_api_key')} ({_('provider_' + provider)}):")
        api_key = getpass.getpass(_('api_key_prompt') + ": ").strip()
        
        if not api_key:
            print(_('api_key_empty'))
            return
        
        if self.pm.save_api_key(api_key, provider):
            print(_('api_key_saved'))
            # 如果这是用户第一次配置API密钥，自动设为当前提供商
            if not self.pm.has_valid_api_key(self.pm.get_api_provider()):
                self.pm.set_api_provider(provider)
                print(f"{_('provider_changed')} {_('provider_' + provider)}")
        else:
            print(_('config_save_error'))
    
    def remove_api_key(self, provider: str):
        """删除API密钥"""
        confirm = input(_('confirm_delete_api_key').format(provider=_('provider_' + provider)) + ": ").strip().lower()
        if confirm in ['y', 'yes']:
            if self.pm.remove_api_key(provider):
                print(_('api_key_removed'))
                # 如果删除的是当前提供商，切换到有密钥的提供商
                if provider == self.pm.get_api_provider():
                    for other_provider in ['deepseek', 'volcengine']:
                        if other_provider != provider and self.pm.has_valid_api_key(other_provider):
                            self.pm.set_api_provider(other_provider)
                            print(f"{_('provider_changed')} {_('provider_' + other_provider)}")
                            break
            else:
                print(_('config_save_error'))
    
    def set_current_provider(self, provider: str):
        """设置当前提供商"""
        if self.pm.set_api_provider(provider):
            print(f"{_('provider_changed')} {_('provider_' + provider)}")
        else:
            print(_('invalid_provider'))
    
    def test_provider_connection(self, provider: str):
        """测试指定提供商的API连接"""
        print(f"\n{_('test_api_connection')}: {_('provider_' + provider)}...")
        
        api_key = self.pm.get_api_key(provider)
        if not api_key:
            print(_('no_api_key_configured'))
            return
        
        try:
            from .core import init_client_for_test
            base_url = self.pm.get_api_base_url(provider)
            model = self.pm.get_api_model(provider)
            
            client = init_client_for_test(api_key, base_url)
            
            # 发送一个简单的测试请求
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": "test"}],
                max_tokens=10
            )
            
            if response.choices and response.choices[0].message.content:
                print(_('api_test_success'))
            else:
                print(_('api_test_failed'))
                
        except Exception as e:
            print(f"{_('api_test_failed')}: {str(e)}")
    
    def test_api_connection(self):
        """测试当前API连接"""
        current_provider = self.pm.get_api_provider()
        self.test_provider_connection(current_provider)
    
    def show_personalization_menu(self):
        """显示个性化设置菜单"""
        print(f"\n{_('personalization_menu')}")
        print(_('feature_coming_soon'))
        try:
            input(_('press_enter_continue'))
        except EOFError:
            # 处理EOF情况（如管道输入）
            pass
    
    def show_current_config(self):
        """显示当前配置状态"""
        print(f"\n{_('current_config_title')}")
        print("=" * 40)
        
        current_provider = self.pm.get_api_provider()
        providers_status = self.pm.get_all_providers_status()
        
        print(f"{_('current_provider')}: {_('provider_' + current_provider)}")
        print()
        
        for provider, status in providers_status.items():
            provider_display = _('provider_' + provider)
            status_text = _('configured') if status['has_key'] else _('not_configured')
            current_mark = "★ " if status['is_current'] else "  "
            
            print(f"{current_mark}{provider_display}:")
            print(f"  {_('api_key_status')}: {status_text}")
            print(f"  {_('base_url')}: {status['base_url']}")
            print(f"  {_('model_name')}: {status['model']}")
            print()
        
        config_file = self.pm.config_file
        print(f"{_('config_location')}: {config_file}")
        
        try:
            input(f"\n{_('press_enter_continue')}")
        except EOFError:
            # 处理EOF情况（如管道输入）
            pass


def check_and_prompt_api_key(pm: PersonalizationManager) -> Optional[str]:
    """检查并提示输入API密钥（用于第一次运行）"""
    current_provider = pm.get_api_provider()
    
    # 检查当前提供商是否有有效的API密钥
    if pm.has_valid_api_key(current_provider):
        return pm.get_api_key(current_provider)
    
    # 检查是否有其他提供商有API密钥
    for provider in ['deepseek', 'volcengine']:
        if pm.has_valid_api_key(provider):
            pm.set_api_provider(provider)
            return pm.get_api_key(provider)
    
    # 没有任何API密钥，提示用户输入
    print(f"\n🔑 {_('missing_api_key')}")
    print("=" * 40)
    print(_('no_api_key_detected'))
    print()
    print(f"1. {_('deepseek_recommended')}")
    print(f"2. {_('volcengine_doubao')}")
    
    while True:
        choice = input(f"\n{_('enter_choice')}: ").strip()
        
        if choice == '1':
            provider = 'deepseek'
            break
        elif choice == '2':
            provider = 'volcengine'
            break
        else:
            print(_('invalid_choice'))
    
    # 输入API密钥
    print(f"\n{_('enter_provider_api_key').format(provider=_('provider_' + provider))}")
    api_key = getpass.getpass(_('api_key_prompt') + ": ").strip()
    
    if not api_key:
        print(_('api_key_empty'))
        return None
    
    # 保存API密钥并设为当前提供商
    if pm.save_api_key(api_key, provider):
        pm.set_api_provider(provider)
        print(_('api_key_saved'))
        return api_key
    else:
        print(_('config_save_error'))
        return None
