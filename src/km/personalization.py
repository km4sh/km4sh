#!/usr/bin/env python3
"""
User personalization and custom prompt management for km
"""

import os
import json
from typing import Dict, Optional, Any
from pathlib import Path
from .i18n import _
from .core import print_info, print_error, print_success, print_warning

class PersonalizationManager:
    """Handle user personalization and custom prompts"""
    
    def __init__(self):
        self.config_dir = Path.home() / '.km'
        self.config_file = self.config_dir / 'personalization.json'
        self.ensure_config_dir()
        self.config = self.load_config()
    
    def ensure_config_dir(self):
        """Ensure configuration directory exists"""
        self.config_dir.mkdir(exist_ok=True)
    
    def load_config(self) -> Dict[str, Any]:
        """Load personalization configuration"""
        default_config = {
            'version': '1.1',
            'api_config': {
                'provider': 'deepseek',  # deepseek, volcengine
                'api_keys': {
                    'deepseek': '',
                    'volcengine': ''
                },
                'custom_base_urls': {
                    'deepseek': 'https://api.deepseek.com',
                    'volcengine': 'https://ark.cn-beijing.volces.com/api/v3'
                },
                'models': {
                    'deepseek': 'deepseek-chat',
                    'volcengine': 'doubao-seed-1-6-flash-250715'
                }
            },
            'user_preferences': {
                'preferred_shell': 'auto',
                'command_style': 'auto',  # auto, verbose, concise, safe
                'explanation_level': 'medium',  # brief, medium, detailed
                'auto_confirm_safe': False,
                'preferred_language': 'auto'  # auto, zh_CN, en_US
            },
            'custom_prompts': {
                'system_prompt_additions': [],
                'command_style_preferences': {},
                'domain_specific_instructions': {}
            },
            'command_history': {
                'enabled': True,
                'max_entries': 100,
                'recent_commands': []
            },
            'personal_context': {
                'work_environment': '',  # developer, sysadmin, student, etc.
                'experience_level': 'intermediate',  # beginner, intermediate, expert
                'common_tasks': [],
                'avoid_commands': []
            }
        }
        
        if not self.config_file.exists():
            self.save_config(default_config)
            return default_config
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
                # Merge with defaults to ensure all keys exist
                return self._merge_configs(default_config, config)
        except (json.JSONDecodeError, IOError):
            print_error(f"[X] {_('config_load_error')}")
            return default_config
    
    def save_config(self, config: Dict[str, Any] = None):
        """Save personalization configuration"""
        if config is None:
            config = self.config
        
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            return True
        except IOError:
            print_error(f"[X] {_('config_save_error')}")
            return False
    
    def get_api_key(self, provider: str = None) -> Optional[str]:
        """Get stored API key for specified provider or current provider"""
        if provider is None:
            provider = self.get_api_provider()
        
        api_config = self.config.get('api_config', {})
        api_keys = api_config.get('api_keys', {})
        return api_keys.get(provider, '')
        
    def save_api_key(self, api_key: str, provider: str = None) -> bool:
        """Save API key for specified provider"""
        if provider is None:
            provider = self.get_api_provider()
            
        self.config.setdefault('api_config', {}).setdefault('api_keys', {})[provider] = api_key
        return self.save_config()
        
    def remove_api_key(self, provider: str = None) -> bool:
        """Remove stored API key for specified provider"""
        if provider is None:
            provider = self.get_api_provider()
            
        api_config = self.config.get('api_config', {})
        api_keys = api_config.get('api_keys', {})
        if provider in api_keys:
            api_keys[provider] = ''
            return self.save_config()
        return True
        
    def get_api_provider(self) -> str:
        """Get current API provider"""
        return self.config.get('api_config', {}).get('provider', 'deepseek')
        
    def set_api_provider(self, provider: str) -> bool:
        """Set current API provider"""
        if provider not in ['deepseek', 'volcengine']:
            return False
        self.config.setdefault('api_config', {})['provider'] = provider
        return self.save_config()
        
    def get_api_base_url(self, provider: str = None) -> str:
        """Get API base URL for provider"""
        if provider is None:
            provider = self.get_api_provider()
            
        api_config = self.config.get('api_config', {})
        base_urls = api_config.get('custom_base_urls', {})
        defaults = {
            'deepseek': 'https://api.deepseek.com',
            'volcengine': 'https://ark.cn-beijing.volces.com/api/v3'
        }
        return base_urls.get(provider, defaults.get(provider, ''))
        
    def get_api_model(self, provider: str = None) -> str:
        """Get API model for provider"""
        if provider is None:
            provider = self.get_api_provider()
            
        api_config = self.config.get('api_config', {})
        models = api_config.get('models', {})
        defaults = {
            'deepseek': 'deepseek-chat',
            'volcengine': 'doubao-seed-1-6-flash-250715'
        }
        return models.get(provider, defaults.get(provider, ''))
        
    def has_valid_api_key(self, provider: str = None) -> bool:
        """Check if provider has a valid API key"""
        api_key = self.get_api_key(provider)
        return bool(api_key and api_key.strip())
        
    def get_all_providers_status(self) -> Dict[str, Dict[str, Any]]:
        """Get status of all API providers"""
        providers = ['deepseek', 'volcengine']
        status = {}
        
        for provider in providers:
            status[provider] = {
                'has_key': self.has_valid_api_key(provider),
                'base_url': self.get_api_base_url(provider),
                'model': self.get_api_model(provider),
                'is_current': provider == self.get_api_provider()
            }
        
        return status
    
    def _merge_configs(self, default: Dict, user: Dict) -> Dict:
        """Merge user config with default config"""
        result = default.copy()
        for key, value in user.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_configs(result[key], value)
            else:
                result[key] = value
        return result
    
    def get_personalized_system_prompt(self, base_prompt: str, locale: str = "zh_CN") -> str:
        """Generate personalized system prompt based on user preferences"""
        # Get user preferences
        prefs = self.config.get('user_preferences', {})
        personal_context = self.config.get('personal_context', {})
        custom_prompts = self.config.get('custom_prompts', {})
        
        # Build personalization additions
        additions = []
        
        # Add work environment context
        work_env = personal_context.get('work_environment')
        if work_env:
            additions.append(_('user_work_env_context').format(work_env=work_env))
        
        # Add experience level
        experience = personal_context.get('experience_level', 'intermediate')
        exp_description = _('experience_' + experience)
        additions.append(_('experience_level_context').format(experience=exp_description))
        
        # Add command style preferences
        command_style = prefs.get('command_style', 'auto')
        if command_style != 'auto':
            style_description = _('command_style_' + command_style)
            additions.append(_('command_style_preference_context').format(style=style_description))
        
        # Add common tasks context
        common_tasks = personal_context.get('common_tasks', [])
        if common_tasks:
            tasks_str = ', '.join(common_tasks)
            additions.append(_('common_tasks_context').format(tasks=tasks_str))
        
        # Add commands to avoid
        avoid_commands = personal_context.get('avoid_commands', [])
        if avoid_commands:
            avoid_str = ', '.join(avoid_commands)
            additions.append(_('avoid_commands_context').format(commands=avoid_str))
        
        # Add custom prompt additions
        custom_additions = custom_prompts.get('system_prompt_additions', [])
        additions.extend(custom_additions)
        
        # Combine base prompt with personalization
        if additions:
            # Use emoji-free version in CI environment
            if os.getenv('CI') or os.getenv('GITHUB_ACTIONS'):
                icon = ""
            else:
                icon = "[*] "
            
            personalization_section = "\n\n" + icon + _('user_personalization_settings') + ":\n" + '\n'.join(f"- {addition}" for addition in additions)
            personalization_notice = "\n\n" + _('personalization_notice')
            
            return base_prompt + personalization_section + personalization_notice
        
        return base_prompt
    
    def update_command_history(self, command: str, instruction: str, success: bool):
        """Update command history"""
        if not self.config.get('command_history', {}).get('enabled', True):
            return
        
        history = self.config.setdefault('command_history', {})
        recent_commands = history.setdefault('recent_commands', [])
        max_entries = history.get('max_entries', 100)
        
        # Add new entry
        entry = {
            'instruction': instruction,
            'command': command,
            'success': success,
            'timestamp': __import__('time').time()
        }
        
        recent_commands.insert(0, entry)
        
        # Limit history size
        if len(recent_commands) > max_entries:
            recent_commands = recent_commands[:max_entries]
            history['recent_commands'] = recent_commands
        
        self.save_config()
    
    def get_command_suggestions(self, instruction: str) -> list:
        """Get command suggestions based on history"""
        if not self.config.get('command_history', {}).get('enabled', True):
            return []
        
        recent_commands = self.config.get('command_history', {}).get('recent_commands', [])
        suggestions = []
        
        # Simple similarity matching
        instruction_lower = instruction.lower()
        for entry in recent_commands[:10]:  # Check last 10 commands
            if entry['success'] and any(word in entry['instruction'].lower() for word in instruction_lower.split()):
                suggestions.append({
                    'command': entry['command'],
                    'instruction': entry['instruction'],
                    'timestamp': entry['timestamp']
                })
        
        return suggestions[:3]  # Return top 3 suggestions
    
    def setup_personalization_wizard(self):
        """Interactive setup wizard for personalization"""
        from rich.console import Console
        from rich.rule import Rule
        console = Console()
        
        print_info(f"[*] {_('personalization_wizard_start')}")
        console.print(Rule())
        
        # Get work environment
        print_info(f"[*] {_('work_environment_question')}")
        print_info(f"1. {_('developer_programmer')}")
        print_info(f"2. {_('system_administrator')}")
        print_info(f"3. {_('student_learner')}")
        print_info(f"4. {_('data_scientist')}")
        print_info(f"5. {_('general_user')}")
        print_info(f"6. {_('other')}")
        console.print(Rule())
        
        try:
            choice = input(f"[?] {_('enter_choice')}: ").strip()
            env_map = {
                '1': 'developer', '2': 'sysadmin', '3': 'student',
                '4': 'data_scientist', '5': 'general', '6': 'other'
            }
            work_env = env_map.get(choice, 'general')
            self.config['personal_context']['work_environment'] = work_env
        except (EOFError, KeyboardInterrupt):
            print_info("[X] " + _("setup_cancelled"))
            return
        
        # Get experience level
        print_info(f"\n[*] {_('experience_level_question')}")
        print_info(f"1. {_('beginner')}")
        print_info(f"2. {_('intermediate')}")
        print_info(f"3. {_('expert')}")
        console.print(Rule())
        
        try:
            choice = input(f"[?] {_('enter_choice')}: ").strip()
            exp_map = {'1': 'beginner', '2': 'intermediate', '3': 'expert'}
            experience = exp_map.get(choice, 'intermediate')
            self.config['personal_context']['experience_level'] = experience
        except (EOFError, KeyboardInterrupt):
            print_info("[X] " + _("setup_cancelled"))
            return
        
        # Get command style preference
        print_info(f"\n[*] {_('command_style_question')}")
        print_info(f"1. {_('command_style_auto')}")
        print_info(f"2. {_('command_style_verbose')}")
        print_info(f"3. {_('command_style_concise')}")
        print_info(f"4. {_('command_style_safe')}")
        console.print(Rule())

        try:
            choice = input(f"[?] {_('enter_choice')}: ").strip()
            style_map = {'1': 'auto', '2': 'verbose', '3': 'concise', '4': 'safe'}
            style = style_map.get(choice, 'auto')
            self.config['user_preferences']['command_style'] = style
        except (EOFError, KeyboardInterrupt):
            print_info("[X] " + _("setup_cancelled"))
            return
        
        # Get custom prompt additions
        print_info(f"\n[*] {_('custom_prompt_question')}")
        print_info(_("custom_prompt_description"))
        print_info(_("custom_prompt_examples"))
        print_info(_("enter_custom_prompt_instructions"))
        console.print(Rule())
        
        custom_prompts = []
        try:
            while True:
                line = input("> ").strip()
                if not line:
                    break
                custom_prompts.append(line)
        except (EOFError, KeyboardInterrupt):
            print_info("[X] " + _("setup_cancelled"))
            return
        
        if custom_prompts:
            self.config['custom_prompts']['system_prompt_additions'] = custom_prompts
            print_success(f"[✓] {_('added_custom_prompts').format(count=len(custom_prompts))}")
        
        # Save configuration
        self.save_config()
        print_success(f"\n[✓] {_('personalization_setup_complete')}")
        print_info(f"[*] {_('config_location')}: {self.config_file}")
    
    def setup_custom_prompts(self):
        """Interactive setup for custom prompts only"""
        from rich.console import Console
        from rich.rule import Rule
        console = Console()
        
        print_info(f"[*] {_('custom_prompt_wizard_start')}")
        console.print(Rule())
        
        print_info(f"[*] {_('custom_prompt_description')}")
        print_info(f"[*] {_('custom_prompt_examples')}")
        
        # Show current custom prompts if any
        current_prompts = self.config.get('custom_prompts', {}).get('system_prompt_additions', [])
        if current_prompts:
            print_info(f"\n[*] {_('current_custom_prompts')} ({len(current_prompts)}):")
        for i, prompt in enumerate(current_prompts, 1):
            print_info(f"  {i}. {prompt}")
        
        print_info(f"\n[*] {_('custom_prompt_options')}")
        print_info(f"1. {_('add_new_custom_prompt')}")
        print_info(f"2. {_('remove_existing_custom_prompt')}")
        print_info(f"3. {_('clear_all_custom_prompts')}")
        print_info(f"4. {_('list_all_custom_prompts')}")
        print_info(f"5. {_('exit')}")
        console.print(Rule())
        
        try:
            choice = input(f"[?] {_('enter_choice')}: ").strip()
            
            if choice == '1':
                self._add_custom_prompt()
            elif choice == '2':
                self._remove_custom_prompt()
            elif choice == '3':
                self._clear_custom_prompts()
            elif choice == '4':
                self._list_custom_prompts()
            elif choice == '5':
                return
            else:
                print_error(f"[X] {_('invalid_choice')}")
                return self.setup_custom_prompts()  # Recursive call for invalid choice
                
        except (EOFError, KeyboardInterrupt):
            print_info(f"[X] {_('setup_cancelled')}")
            return
    
    def _add_custom_prompt(self):
        """Add a new custom prompt"""
        print_info(f"[*] {_('add_custom_prompt_instruction')}")
        try:
            prompt = input("> ").strip()
            if prompt:
                prompts = self.config.setdefault('custom_prompts', {}).setdefault('system_prompt_additions', [])
                prompts.append(prompt)
                self.save_config()
                print_success(f"[✓] {_('custom_prompt_added')}: {prompt}")
            else:
                print_info(f"[*] {_('empty_prompt_ignored')}")
        except (EOFError, KeyboardInterrupt):
            print_info(f"[X] {_('setup_cancelled')}")
    
    def _remove_custom_prompt(self):
        """Remove an existing custom prompt"""
        prompts = self.config.get('custom_prompts', {}).get('system_prompt_additions', [])
        if not prompts:
            print_info(f"[*] {_('no_custom_prompts')}")
            return
        
        print_info(f"[*] {_('select_prompt_to_remove')}")
        for i, prompt in enumerate(prompts, 1):
            print_info(f"  {i}. {prompt}")
        
        try:
            choice = input(f"[?] {_('enter_choice')}: ").strip()
            idx = int(choice) - 1
            if 0 <= idx < len(prompts):
                removed = prompts.pop(idx)
                self.save_config()
                print_success(f"[✓] {_('custom_prompt_removed')}: {removed}")
            else:
                print_error(f"[X] {_('invalid_choice')}")
        except (ValueError, EOFError, KeyboardInterrupt):
            print_info(f"[X] {_('setup_cancelled')}")
    
    def _clear_custom_prompts(self):
        """Clear all custom prompts"""
        prompts = self.config.get('custom_prompts', {}).get('system_prompt_additions', [])
        if not prompts:
            print_info(f"[*] {_('no_custom_prompts')}")
            return
        
        try:
            confirm = input(f"[?] {_('confirm_clear_prompts')} (y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                self.config['custom_prompts']['system_prompt_additions'] = []
                self.save_config()
                print_success(f"[✓] {_('all_prompts_cleared')}")
            else:
                print_info(f"[*] {_('operation_cancelled')}")
        except (EOFError, KeyboardInterrupt):
            print_info(f"[X] {_('setup_cancelled')}")
    
    def _list_custom_prompts(self):
        """List all current custom prompts"""
        prompts = self.config.get('custom_prompts', {}).get('system_prompt_additions', [])
        if not prompts:
            print_info(f"[*] {_('no_custom_prompts')}")
            return
        
        print_info(f"\n[*] {_('current_custom_prompts')} ({len(prompts)}):")
        for i, prompt in enumerate(prompts, 1):
            print_info(f"  {i}. {prompt}")
        print_info("")
    
    def get_config_summary(self) -> Dict[str, Any]:
        """Get a summary of current configuration"""
        custom_prompts = self.config.get('custom_prompts', {}).get('system_prompt_additions', [])
        return {
            'config_file': str(self.config_file),
            'work_environment': self.config.get('personal_context', {}).get('work_environment'),
            'experience_level': self.config.get('personal_context', {}).get('experience_level'),
            'command_style': self.config.get('user_preferences', {}).get('command_style'),
            'history_enabled': self.config.get('command_history', {}).get('enabled'),
            'history_entries': len(self.config.get('command_history', {}).get('recent_commands', [])),
            'custom_prompts_count': len(custom_prompts),
            'custom_prompts': custom_prompts[:3] if len(custom_prompts) > 3 else custom_prompts  # Show max 3 for summary
        }

# Global instance
_personalization_manager = None

def get_personalization_manager() -> PersonalizationManager:
    """Get personalization manager instance"""
    global _personalization_manager
    if _personalization_manager is None:
        _personalization_manager = PersonalizationManager()
    return _personalization_manager

def init_personalization_manager() -> PersonalizationManager:
    """Initialize personalization manager"""
    global _personalization_manager
    _personalization_manager = PersonalizationManager()
    return _personalization_manager
