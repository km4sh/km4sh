#!/usr/bin/env python3
"""
Configuration management for km4sh
"""

import getpass
from typing import Optional, Dict, Any
from .personalization import PersonalizationManager
from .i18n import _
from .core import init_client, print_info, print_error, print_success, print_warning, print_question
try:
    from rich.console import Console
    from rich.rule import Rule
    console = Console()
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False


class ConfigManager:
    """Handle interactive configuration management"""
    
    def __init__(self):
        self.pm = PersonalizationManager()
        self.personalization_config = PersonalizationConfigManager(self)
    
    def show_main_menu(self):
        """显示主配置菜单"""
        while True:
            print_info(f"\n[*] {_('config_menu_title')}")
            if RICH_AVAILABLE:
                console.print(Rule(style="dim"))
            else:
                print("-" * 50)
            
            options = _('config_options')
            for i, option in enumerate(options, 1):
                print_info(f"  {i}. {option}")
            
            if RICH_AVAILABLE:
                console.print(Rule(style="dim"))
            else:
                print("-" * 50)
            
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
            if RICH_AVAILABLE:
                console.print(Rule(style="dim"))
            else:
                print("-" * 50)
            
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
            
            if RICH_AVAILABLE:
                console.print(Rule(style="dim"))
            else:
                print("-" * 50)
            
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
        if RICH_AVAILABLE:
            console.print(Rule(style="dim"))
        else:
            print("-" * 50)
        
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
        
        if RICH_AVAILABLE:
            console.print(Rule(style="dim"))
        else:
            print("-" * 50)
        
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
            if RICH_AVAILABLE:
                console.print(Rule(style="dim"))
            else:
                print("-" * 50)
            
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
            
            if RICH_AVAILABLE:
                console.print(Rule(style="dim"))
            else:
                print("-" * 50)
            
            try:
                choice = input(f"\n[?] {_('enter_choice')}: ").strip()
            except EOFError:
                print_info(f"[X] {_('operation_cancelled')}")
                break
            
            if choice == '1':
                self.pm.setup_personalization_wizard()
            elif choice == '2':
                self.personalization_config.setup_basic_preferences()
            elif choice == '3':
                self.personalization_config.setup_command_style()
            elif choice == '4':
                self.pm.setup_custom_prompts()
            elif choice == '5':
                self.personalization_config.show_detailed_personalization_config()
            elif choice == '6':
                break
            else:
                print_error(f"[X] {_('invalid_choice')}")
    
    def show_current_config(self):
        """显示当前配置状态"""
        print_info(f"\n[*] {_('current_config_title')}")
        if RICH_AVAILABLE:
            console.print(Rule(style="dim"))
        else:
            print("-" * 50)
        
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
        
        if RICH_AVAILABLE:
            console.print(Rule(style="dim"))
        else:
            print("-" * 50)
        
        try:
            input(f"\n[?] {_('press_enter_continue')}")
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
    print_warning(f"\n[!] {_('missing_api_key')}")
    if RICH_AVAILABLE:
        console.print(Rule(style="dim"))
    else:
        print("-" * 50)
    print_info(f"[*] {_('no_api_key_detected')}")
    print()
    print_info(f"  1. {_('deepseek_recommended')}")
    print_info(f"  2. {_('volcengine_doubao')}")
    
    while True:
        choice = input(f"\n[?] {_('enter_choice')}: ").strip()
        
        if choice == '1':
            provider = 'deepseek'
            break
        elif choice == '2':
            provider = 'volcengine'
            break
        else:
            print_error(f"[X] {_('invalid_choice')}")
    
    # 输入API密钥
    print_info(f"\n[*] {_('enter_provider_api_key').format(provider=_('provider_' + provider))}")
    api_key = getpass.getpass(f"[?] {_('api_key_prompt')}: ").strip()
    
    if not api_key:
        print_error(f"[X] {_('api_key_empty')}")
        return None
    
    # 保存API密钥并设为当前提供商
    if pm.save_api_key(api_key, provider):
        pm.set_api_provider(provider)
        print_success(f"[✓] {_('api_key_saved')}")
        return api_key
    else:
        print_error(f"[X] {_('config_save_error')}")
        return None


class PersonalizationConfigManager:
    """Additional personalization configuration methods for ConfigManager"""
    
    def __init__(self, config_manager):
        self.cm = config_manager
        self.pm = config_manager.pm
    
    def setup_basic_preferences(self):
        """设置基本个人偏好"""
        print_info(f"\n[*] {_('basic_preferences_setup')}")
        if RICH_AVAILABLE:
            console.print(Rule(style="dim"))
        else:
            print("-" * 50)
        
        # 当前设置
        current_env = self.pm.config.get('personal_context', {}).get('work_environment', '')
        current_exp = self.pm.config.get('personal_context', {}).get('experience_level', 'intermediate')
        
        print_info(f"[*] {_('current_work_env')}: {current_env or _('not_set')}")
        print_info(f"[*] {_('current_experience')}: {current_exp}")
        print()
        
        # 设置工作环境
        print_info(f"[*] {_('choose_work_environment')}:")
        print_info(f"  1. {_('developer_programmer')}")
        print_info(f"  2. {_('system_administrator')}")
        print_info(f"  3. {_('student_learner')}")
        print_info(f"  4. {_('data_scientist')}")
        print_info(f"  5. {_('general_user')}")
        print_info(f"  6. {_('other')}")
        print_info(f"  7. {_('keep_current_setting')}")
        
        try:
            choice = input(f"\n[?] {_('enter_choice')}: ").strip()
            env_map = {
                '1': 'developer', '2': 'sysadmin', '3': 'student',
                '4': 'data_scientist', '5': 'general', '6': 'other'
            }
            if choice in env_map:
                self.pm.config.setdefault('personal_context', {})['work_environment'] = env_map[choice]
                print_success(f"[✓] {_('work_env_set_to')}: {env_map[choice]}")
            elif choice != '7':
                print_error(f"[X] {_('invalid_choice')}")
                return
        except (EOFError, KeyboardInterrupt):
            print_info(f"[X] {_('operation_cancelled')}")
            return
        
        # 设置经验水平
        print_info(f"\n[*] {_('choose_experience_level')}:")
        print_info(f"  1. {_('beginner_detailed')}")
        print_info(f"  2. {_('intermediate_balanced')}")
        print_info(f"  3. {_('expert_advanced')}")
        print_info(f"  4. {_('keep_current_setting')}")
        
        try:
            choice = input(f"\n[?] {_('enter_choice')}: ").strip()
            exp_map = {'1': 'beginner', '2': 'intermediate', '3': 'expert'}
            if choice in exp_map:
                self.pm.config.setdefault('personal_context', {})['experience_level'] = exp_map[choice]
                print_success(f"[✓] {_('experience_set_to')}: {exp_map[choice]}")
            elif choice != '4':
                print_error(f"[X] {_('invalid_choice')}")
                return
        except (EOFError, KeyboardInterrupt):
            print_info(f"[X] {_('operation_cancelled')}")
            return
        
        # 保存配置
        if self.pm.save_config():
            print_success(f"[✓] {_('basic_preferences_saved')}")
        else:
            print_error(f"[X] {_('save_config_failed')}")
    
    def setup_command_style(self):
        """设置命令输出风格"""
        print_info(f"\n[*] {_('command_style_setup')}")
        if RICH_AVAILABLE:
            console.print(Rule(style="dim"))
        else:
            print("-" * 50)
        
        current_style = self.pm.config.get('user_preferences', {}).get('command_style', 'auto')
        current_level = self.pm.config.get('user_preferences', {}).get('explanation_level', 'medium')
        current_confirm = self.pm.config.get('user_preferences', {}).get('auto_confirm_safe', False)
        
        print_info(f"[*] {_('current_command_style')}: {current_style}")
        print_info(f"[*] {_('current_explanation_level')}: {current_level}")
        print_info(f"[*] {_('auto_confirm_safe_commands')}: {_('yes') if current_confirm else _('no')}")
        print()
        
        # 命令风格设置
        print_info(f"[*] {_('choose_command_style')}:")
        print_info(f"  1. {_('auto_intelligent')}")
        print_info(f"  2. {_('verbose_detailed')}")
        print_info(f"  3. {_('concise_simple')}")
        print_info(f"  4. {_('safe_priority')}")
        print_info(f"  5. {_('keep_current_setting')}")
        
        try:
            choice = input(f"\n[?] {_('enter_choice')}: ").strip()
            style_map = {'1': 'auto', '2': 'verbose', '3': 'concise', '4': 'safe'}
            if choice in style_map:
                self.pm.config.setdefault('user_preferences', {})['command_style'] = style_map[choice]
                print_success(f"[✓] {_('command_style_set_to')}: {style_map[choice]}")
            elif choice != '5':
                print_error(f"[X] {_('invalid_choice')}")
                return
        except (EOFError, KeyboardInterrupt):
            print_info(f"[X] {_('operation_cancelled')}")
            return
        
        # 说明详细程度设置
        print_info(f"\n[*] {_('choose_explanation_level')}:")
        print_info(f"  1. {_('brief_minimal')}")
        print_info(f"  2. {_('medium_balanced')}")
        print_info(f"  3. {_('detailed_complete')}")
        print_info(f"  4. {_('keep_current_setting')}")
        
        try:
            choice = input(f"\n[?] {_('enter_choice')}: ").strip()
            level_map = {'1': 'brief', '2': 'medium', '3': 'detailed'}
            if choice in level_map:
                self.pm.config.setdefault('user_preferences', {})['explanation_level'] = level_map[choice]
                print_success(f"[✓] {_('explanation_level_set_to')}: {level_map[choice]}")
            elif choice != '4':
                print_error(f"[X] {_('invalid_choice')}")
                return
        except (EOFError, KeyboardInterrupt):
            print_info(f"[X] {_('operation_cancelled')}")
            return
        
        # 自动确认设置
        print_info(f"\n[*] {_('auto_confirm_setting')}:")
        print_info(f"  1. {_('yes_auto_execute')}")
        print_info(f"  2. {_('no_always_ask')}")
        print_info(f"  3. {_('keep_current_setting')}")
        
        try:
            choice = input(f"\n[?] {_('enter_choice')}: ").strip()
            if choice == '1':
                self.pm.config.setdefault('user_preferences', {})['auto_confirm_safe'] = True
                print_success(f"[✓] {_('auto_confirm_enabled')}")
            elif choice == '2':
                self.pm.config.setdefault('user_preferences', {})['auto_confirm_safe'] = False
                print_success(f"[✓] {_('auto_confirm_disabled')}")
            elif choice != '3':
                print_error(f"[X] {_('invalid_choice')}")
                return
        except (EOFError, KeyboardInterrupt):
            print_info(f"[X] {_('operation_cancelled')}")
            return
        
        # 保存配置
        if self.pm.save_config():
            print_success(f"[✓] {_('command_style_settings_saved')}")
        else:
            print_error(f"[X] {_('save_config_failed')}")
    
    def show_detailed_personalization_config(self):
        """显示详细的个性化配置"""
        print_info(f"\n[*] {_('detailed_personalization_config')}")
        if RICH_AVAILABLE:
            console.print(Rule(style="dim"))
        else:
            print("-" * 50)
        
        # 基本信息
        personal_context = self.pm.config.get('personal_context', {})
        user_prefs = self.pm.config.get('user_preferences', {})
        custom_prompts = self.pm.config.get('custom_prompts', {})
        history = self.pm.config.get('command_history', {})
        
        print_info(f"[*] {_('personal_background')}:")
        print_info(f"  [*] {_('current_work_env')}: {personal_context.get('work_environment', _('not_set'))}")
        print_info(f"  [*] {_('current_experience')}: {personal_context.get('experience_level', 'intermediate')}")
        common_tasks = personal_context.get('common_tasks', [])
        if common_tasks:
            print_info(f"  [*] {_('common_tasks')}: {', '.join(common_tasks)}")
        avoid_commands = personal_context.get('avoid_commands', [])
        if avoid_commands:
            print_info(f"  [*] {_('avoid_commands')}: {', '.join(avoid_commands)}")
        
        print_info(f"\n[*] {_('user_preferences')}:")
        print_info(f"  [*] {_('current_command_style')}: {user_prefs.get('command_style', 'auto')}")
        print_info(f"  [*] {_('current_explanation_level')}: {user_prefs.get('explanation_level', 'medium')}")
        print_info(f"  [*] {_('auto_confirm_safe_commands')}: {_('yes') if user_prefs.get('auto_confirm_safe', False) else _('no')}")
        print_info(f"  [*] {_('preferred_language')}: {user_prefs.get('preferred_language', 'auto')}")
        print_info(f"  [*] {_('preferred_shell')}: {user_prefs.get('preferred_shell', 'auto')}")
        
        print_info(f"\n[*] {_('custom_prompts')}:")
        prompt_additions = custom_prompts.get('system_prompt_additions', [])
        if prompt_additions:
            for i, prompt in enumerate(prompt_additions, 1):
                print_info(f"  {i}. {prompt}")
        else:
            print_info(f"  [*] {_('no_custom_prompts_set')}")
        
        print_info(f"\n[*] {_('command_history')}:")
        history_status = _('history_enabled') if history.get('enabled', True) else _('history_disabled')
        print_info(f"  [*] {_('command_history')}: {history_status}")
        print_info(f"  [*] {_('max_entries')}: {history.get('max_entries', 100)}")
        recent_count = len(history.get('recent_commands', []))
        print_info(f"  [*] {_('current_entries')}: {recent_count}")
        
        print_info(f"\n📁 {_('config_file')}: {self.pm.config_file}")
        
        try:
            input(f"\n{_('press_enter_continue')}")
        except EOFError:
            pass
