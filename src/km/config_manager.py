#!/usr/bin/env python3
"""
Configuration management for km4sh
"""

import getpass
from typing import Optional, Dict, Any
from .personalization import PersonalizationManager
from .i18n import _
from .core import init_client, print_info, print_error, print_success, print_warning, print_question, print_separator


class ConfigManager:
    """Handle interactive configuration management"""
    
    def __init__(self):
        self.pm = PersonalizationManager()
    
    def show_main_menu(self):
        """显示主配置菜单"""
        while True:
            print_info(f"\n[*] {_('config_menu_title')}")
            print_separator()
            
            options = _('config_options')
            for i, option in enumerate(options, 1):
                print_info(f"  {i}. {option}")
            
            print_separator()
            
            try:
                choice = input(f"\n[?] {_('enter_choice')}: ").strip()
            except EOFError:
                operation_cancelled_msg = _("operation_cancelled")
                print_error(f"[X] {operation_cancelled_msg}")
                break
            
            if choice == '1':
                self.show_api_provider_menu()
            elif choice == '2':
                self.show_personalization_menu()
            elif choice == '3':
                self.show_current_config()
            elif choice == '4':
                self.test_api_connection()
            elif choice == '5':
                print_info(f"[✓] {_('operation_cancelled')}")
                break
            else:
                print_error(f"[X] {_('invalid_choice')}")
    
    def show_api_provider_menu(self):
        """显示API提供商配置菜单"""
        while True:
            print_info(f"\n[*] {_('api_provider_menu')}")
            print_separator()
            
            # 显示当前状态
            current_provider = self.pm.get_api_provider()
            providers_status = self.pm.get_all_providers_status()
            
            print_info(f"  {_('current_provider')}: {_('provider_' + current_provider)}")
            print()
            
            # 显示所有提供商状态
            provider_names = ['deepseek', 'volcengine']
            for i, provider in enumerate(provider_names, 1):
                status = providers_status[provider]
                status_text = _('configured') if status['has_key'] else _('not_configured')
                current_mark = "[✓]" if status['is_current'] else "[ ]"
                provider_display = _('provider_' + provider)
                print_info(f"  {current_mark} {i}. {provider_display} ({status_text})")
            
            print_info(f"  [ ] 3. {_('available_providers')[2]}")  # Back to main menu
            
            print_separator()
            
            choice = input(f"\n[?] {_('enter_choice')}: ").strip()
            
            if choice == '1':
                self.configure_provider('deepseek')
            elif choice == '2':
                self.configure_provider('volcengine')
            elif choice == '3':
                break
            else:
                invalid_choice_msg = _('invalid_choice')
                print_error(f"[X] {invalid_choice_msg}")
    
    def configure_provider(self, provider: str):
        """配置指定的API提供商"""
        provider_display = _('provider_' + provider)
        print_info(f"\n[*] {_('api_provider_config')}: {provider_display}")
        print_separator()
        
        # 显示当前状态
        current_key = self.pm.get_api_key(provider)
        has_key = self.pm.has_valid_api_key(provider)
        
        status_icon = "[✓]" if has_key else "[X]"
        print_info(f"  {status_icon} {_('api_key_status')}: {_('configured') if has_key else _('not_configured')}")
        if has_key:
            masked_key = current_key[:8] + "..." + current_key[-4:] if len(current_key) > 12 else "***"
            print_info(f"  [*] API Key: {masked_key}")
        
        print_info(f"  [*] {_('base_url')}: {self.pm.get_api_base_url(provider)}")
        print_info(f"  [*] {_('model_name')}: {self.pm.get_api_model(provider)}")
        
        print()
        print_info(f"[*] {_('provider_options')}:")
        print_info(f"  1. {_('set_update_api_key')}")
        if has_key:
            print_info(f"  2. {_('delete_api_key')}")
            print_info(f"  3. {_('set_as_current_provider')}")
            print_info(f"  4. {_('test_connection')}")
            print_info(f"  5. {_('back_to_menu')}")
        else:
            print_info(f"  2. {_('back_to_menu')}")
        
        print_separator()
        
        choice = input(f"\n[?] {_('enter_choice')}: ").strip()
        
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
            print_error(f"[X] {_('invalid_choice')}")
    
    def set_api_key(self, provider: str):
        """设置API密钥"""
        print_info(f"\n[*] {_('enter_api_key')} ({_('provider_' + provider)}):")
        api_key = getpass.getpass(f"[?] {_('api_key_prompt')}: ").strip()
        
        if not api_key:
            print_error(f"[X] {_('api_key_empty')}")
            return
        
        if self.pm.save_api_key(api_key, provider):
            print_success(f"[✓] {_('api_key_saved')}")
            # 如果这是用户第一次配置API密钥，自动设为当前提供商
            if not self.pm.has_valid_api_key(self.pm.get_api_provider()):
                self.pm.set_api_provider(provider)
                print_success(f"[✓] {_('provider_changed')} {_('provider_' + provider)}")
        else:
            print_error(f"[X] {_('config_save_error')}")
    
    def remove_api_key(self, provider: str):
        """删除API密钥"""
        confirm = input(f"[?] {_('confirm_delete_api_key').format(provider=_('provider_' + provider))}: ").strip().lower()
        if confirm in ['y', 'yes']:
            if self.pm.remove_api_key(provider):
                print_success(f"[✓] {_('api_key_removed')}")
                # 如果删除的是当前提供商，切换到有密钥的提供商
                if provider == self.pm.get_api_provider():
                    for other_provider in ['deepseek', 'volcengine']:
                        if other_provider != provider and self.pm.has_valid_api_key(other_provider):
                            self.pm.set_api_provider(other_provider)
                            print_success(f"[✓] {_('provider_changed')} {_('provider_' + other_provider)}")
                            break
            else:
                print_error(f"[X] {_('config_save_error')}")
    
    def set_current_provider(self, provider: str):
        """设置当前提供商"""
        if self.pm.set_api_provider(provider):
            print_success(f"[✓] {_('provider_changed')} {_('provider_' + provider)}")
        else:
            print_error(f"[X] {_('invalid_provider')}")
    
    def test_provider_connection(self, provider: str):
        """测试指定提供商的API连接"""
        print_info(f"\n[*] {_('test_api_connection')}: {_('provider_' + provider)}...")
        
        api_key = self.pm.get_api_key(provider)
        if not api_key:
            print_error(f"[X] {_('no_api_key_configured')}")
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
                print_success(f"[✓] {_('api_test_success')}")
            else:
                print_error(f"[X] {_('api_test_failed')}")
                
        except Exception as e:
            print_error(f"[X] {_('api_test_failed')}: {str(e)}")
    
    def test_api_connection(self):
        """测试当前API连接"""
        current_provider = self.pm.get_api_provider()
        self.test_provider_connection(current_provider)
    
    def show_personalization_menu(self):
        """显示个性化设置菜单"""
        while True:
            print_info(f"\n[*] {_('personalization_menu')}")
            print_separator()
            
            # 显示当前设置概览
            summary = self.pm.get_config_summary()
            print_info(f"[*] {_('current_config_title')}:")
            print_info(f"  [*] {_('current_work_env')}: {summary.get('work_environment', _('not_set'))}")
            print_info(f"  [*] {_('current_experience')}: {summary.get('experience_level', 'intermediate')}")
            print_info(f"  [*] {_('current_command_style')}: {summary.get('command_style', 'auto')}")
            print_info(f"  [*] {_('custom_prompts')}: {summary.get('custom_prompts_count', 0)} {_('items')}")
            print()
            
            print_info(f"[*] {_('options')}:")
            print_info(f"  1. {_('full_personalization_wizard')}")
            print_info(f"  2. {_('setup_work_env_experience')}")
            print_info(f"  3. {_('setup_command_output_style')}")
            print_info(f"  4. {_('manage_custom_prompts')}")
            print_info(f"  5. {_('view_full_configuration')}")
            print_info(f"  6. {_('back_to_main_menu')}")
            
            print_separator()
            
            try:
                choice = input(f"\n[?] {_('enter_choice')}: ").strip()
            except EOFError:
                print_info(f"[X] {_('operation_cancelled')}")
                break
            
            if choice == '1':
                self.pm.setup_personalization_wizard()
            elif choice == '2':
                # Basic preferences setup - directly use personalization manager
                self.setup_basic_preferences()
            elif choice == '3':
                # Command style setup
                self.setup_command_style()
            elif choice == '4':
                self.pm.setup_custom_prompts()
            elif choice == '5':
                self.show_detailed_personalization_config()
            elif choice == '6':
                break
            else:
                print_error(f"[X] {_('invalid_choice')}")
    
    def setup_basic_preferences(self):
        """Setup basic personalization preferences"""
        print_info(f"\n[*] Basic Preferences Setup")
        print_separator()
        
        # Get work environment
        print_info(f"[*] {_('work_environment_question')}")
        print_info(f"1. {_('developer_programmer')}")
        print_info(f"2. {_('system_administrator')}")
        print_info(f"3. {_('student_learner')}")
        print_info(f"4. {_('data_scientist')}")
        print_info(f"5. {_('general_user')}")
        print_info(f"6. {_('other')}")
        
        try:
            choice = input(f"[?] {_('enter_choice')}: ").strip()
            env_map = {
                '1': 'developer', '2': 'sysadmin', '3': 'student',
                '4': 'data_scientist', '5': 'general', '6': 'other'
            }
            work_env = env_map.get(choice, 'general')
            self.pm.config['personal_context']['work_environment'] = work_env
            self.pm.save_config()
            print_success(f"[✓] Work environment set to: {work_env}")
        except (EOFError, KeyboardInterrupt):
            print_info("[X] " + _("setup_cancelled"))
    
    def setup_command_style(self):
        """Setup command style preferences"""
        print_info(f"\n[*] Command Style Setup")
        print_separator()
        
        print_info(f"[*] {_('command_style_question')}")
        print_info(f"1. {_('command_style_auto')}")
        print_info(f"2. {_('command_style_verbose')}")
        print_info(f"3. {_('command_style_concise')}")
        print_info(f"4. {_('command_style_safe')}")
        
        try:
            choice = input(f"[?] {_('enter_choice')}: ").strip()
            style_map = {'1': 'auto', '2': 'verbose', '3': 'concise', '4': 'safe'}
            style = style_map.get(choice, 'auto')
            self.pm.config['user_preferences']['command_style'] = style
            self.pm.save_config()
            print_success(f"[✓] Command style set to: {style}")
        except (EOFError, KeyboardInterrupt):
            print_info("[X] " + _("setup_cancelled"))
    
    def show_detailed_personalization_config(self):
        """Show detailed personalization configuration"""
        print_info(f"\n[*] Detailed Configuration")
        print_separator()
        
        summary = self.pm.get_config_summary()
        
        print_info(f"[*] Personal Context:")
        print_info(f"  Work Environment: {summary.get('work_environment', 'Not set')}")
        print_info(f"  Experience Level: {summary.get('experience_level', 'intermediate')}")
        
        print_info(f"\n[*] Preferences:")
        print_info(f"  Command Style: {summary.get('command_style', 'auto')}")
        
        print_info(f"\n[*] Custom Prompts: {summary.get('custom_prompts_count', 0)}")
        custom_prompts = summary.get('custom_prompts', [])
        for i, prompt in enumerate(custom_prompts, 1):
            print_info(f"  {i}. {prompt}")
        
        print_info(f"\n[*] Configuration File: {summary.get('config_file')}")
        
        print_separator()
        
        try:
            input(f"\n[?] {_('press_enter_continue')}")
        except EOFError:
            pass
    
    def show_current_config(self):
        """显示当前配置"""
        print_info(f"\n[*] {_('current_config')}")
        print_separator()
        
        current_provider = self.pm.get_api_provider()
        providers_status = self.pm.get_all_providers_status()
        
        print_info(f"[*] {_('current_provider')}: {_('provider_' + current_provider)}")
        print()
        
        for provider, status in providers_status.items():
            provider_display = _('provider_' + provider)
            status_text = _('configured') if status['has_key'] else _('not_configured')
            current_mark = "[✓]" if status['is_current'] else "[ ]"
            
            print_info(f"{current_mark} {provider_display}:")
            status_icon = "[✓]" if status['has_key'] else "[X]"
            print_info(f"  {status_icon} {_('api_key_status')}: {status_text}")
            print_info(f"  [*] {_('base_url')}: {status['base_url']}")
            print_info(f"  [*] {_('model_name')}: {status['model']}")
            print()
        
        config_file = self.pm.config_file
        print_info(f"[*] {_('config_location')}: {config_file}")
        
        print_separator()
        
        try:
            input(f"\n[?] {_('press_enter_continue')}")
        except EOFError:
            # 处理EOF情况（如管道输入）
            pass


def check_and_prompt_api_key(pm: PersonalizationManager) -> Optional[str]:
    """Check for API key and prompt if needed"""
    
    from .core import print_success, print_error, print_info, print_warning
    
    # Check if we have a valid API key for the current provider
    current_provider = pm.get_api_provider()
    api_key = pm.get_api_key(current_provider)
    
    if not api_key:
        print_warning(f"[!] {_('no_api_key_found').format(provider=_('provider_' + current_provider))}")
        print_info(f"[*] {_('api_key_setup_options')}")
        print_info(f"1. {_('enter_api_key_now')}")
        print_info(f"2. {_('run_configuration_wizard')}")
        print_info(f"3. {_('exit')}")
        
        print_separator()
        
        try:
            choice = input(f"[?] {_('enter_choice')}: ").strip()
        except EOFError:
            print_error(f"[X] {_('setup_cancelled')}")
            return None
        
        if choice == '1':
            api_key = getpass.getpass(f"[?] {_('api_key_prompt')}: ").strip()
            if api_key:
                if pm.save_api_key(api_key, current_provider):
                    print_success(f"[✓] {_('api_key_saved')}")
                    return api_key
                else:
                    print_error(f"[X] {_('config_save_error')}")
                    return None
            else:
                print_error(f"[X] {_('api_key_empty')}")
                return None
        elif choice == '2':
            # Run configuration wizard
            from .config_manager import ConfigManager
            config_manager = ConfigManager()
            config_manager.show_main_menu()
            # After wizard, check again
            return pm.get_api_key(current_provider)
        else:
            print_info(f"[X] {_('setup_cancelled')}")
            return None
    
    return api_key


class PersonalizationConfigManager:
    """Handle personalization-specific configuration"""
    
    def __init__(self, config_manager: ConfigManager):
        self.config_manager = config_manager
        self.pm = config_manager.pm
