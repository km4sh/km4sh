#!/usr/bin/env python3
"""
User personalization and custom prompt management for km
"""

import os
import json
from typing import Dict, Optional, Any
from pathlib import Path
from .i18n import _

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
            'version': '1.0',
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
            print(_("config_load_error"))
            return default_config
    
    def save_config(self, config: Dict[str, Any] = None):
        """Save personalization configuration"""
        if config is None:
            config = self.config
        
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
        except IOError:
            print(_("config_save_error"))
    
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
            if locale == "zh_CN":
                additions.append(f"用户工作环境: {work_env}")
            else:
                additions.append(f"User work environment: {work_env}")
        
        # Add experience level
        experience = personal_context.get('experience_level', 'intermediate')
        if locale == "zh_CN":
            exp_map = {
                'beginner': '初学者 - 提供详细说明和安全提示',
                'intermediate': '中级用户 - 提供平衡的详细程度',
                'expert': '专家用户 - 可以使用高级命令'
            }
            additions.append(f"经验水平: {exp_map.get(experience, experience)}")
        else:
            exp_map = {
                'beginner': 'beginner - provide detailed explanations and safety tips',
                'intermediate': 'intermediate - provide balanced detail level',
                'expert': 'expert - can use advanced commands'
            }
            additions.append(f"Experience level: {exp_map.get(experience, experience)}")
        
        # Add command style preferences
        command_style = prefs.get('command_style', 'auto')
        if command_style != 'auto':
            if locale == "zh_CN":
                style_map = {
                    'verbose': '详细模式 - 包含完整参数说明',
                    'concise': '简洁模式 - 使用最简单的命令形式',
                    'safe': '安全模式 - 优先选择最安全的命令'
                }
                additions.append(f"命令风格偏好: {style_map.get(command_style, command_style)}")
            else:
                style_map = {
                    'verbose': 'verbose - include full parameter explanations',
                    'concise': 'concise - use simplest command forms',
                    'safe': 'safe - prioritize safest commands'
                }
                additions.append(f"Command style preference: {style_map.get(command_style, command_style)}")
        
        # Add common tasks context
        common_tasks = personal_context.get('common_tasks', [])
        if common_tasks:
            tasks_str = ', '.join(common_tasks)
            if locale == "zh_CN":
                additions.append(f"常用任务类型: {tasks_str}")
            else:
                additions.append(f"Common task types: {tasks_str}")
        
        # Add commands to avoid
        avoid_commands = personal_context.get('avoid_commands', [])
        if avoid_commands:
            avoid_str = ', '.join(avoid_commands)
            if locale == "zh_CN":
                additions.append(f"避免使用的命令: {avoid_str}")
            else:
                additions.append(f"Commands to avoid: {avoid_str}")
        
        # Add custom prompt additions
        custom_additions = custom_prompts.get('system_prompt_additions', [])
        additions.extend(custom_additions)
        
        # Combine base prompt with personalization
        if additions:
            if locale == "zh_CN":
                personalization_section = "\n\n🎯 用户个性化设置:\n" + '\n'.join(f"- {addition}" for addition in additions)
                personalization_notice = "\n\n注意: 以上是用户的个性化需求，请在生成命令时考虑这些偏好。但是，仍然必须遵循原始要求：只输出一行完整的shell命令，不要添加任何解释、注释或额外文本。"
            else:
                personalization_section = "\n\n🎯 User Personalization Settings:\n" + '\n'.join(f"- {addition}" for addition in additions)
                personalization_notice = "\n\nNote: The above are user's personalized requirements. Please consider these preferences when generating commands. However, you must still follow the original requirements: output only one complete shell command line, without any explanations, comments, or extra text."
            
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
        print(_("personalization_wizard_start"))
        print("=" * 50)
        
        # Get work environment
        print(_("work_environment_question"))
        print("1. Developer/Programmer")
        print("2. System Administrator")
        print("3. Student/Learner")
        print("4. Data Scientist")
        print("5. General User")
        print("6. Other")
        
        try:
            choice = input(_("enter_choice") + ": ").strip()
            env_map = {
                '1': 'developer', '2': 'sysadmin', '3': 'student',
                '4': 'data_scientist', '5': 'general', '6': 'other'
            }
            work_env = env_map.get(choice, 'general')
            self.config['personal_context']['work_environment'] = work_env
        except (EOFError, KeyboardInterrupt):
            print(_("setup_cancelled"))
            return
        
        # Get experience level
        print(f"\n{_('experience_level_question')}")
        print("1. Beginner")
        print("2. Intermediate") 
        print("3. Expert")
        
        try:
            choice = input(_("enter_choice") + ": ").strip()
            exp_map = {'1': 'beginner', '2': 'intermediate', '3': 'expert'}
            experience = exp_map.get(choice, 'intermediate')
            self.config['personal_context']['experience_level'] = experience
        except (EOFError, KeyboardInterrupt):
            print(_("setup_cancelled"))
            return
        
        # Get command style preference
        print(f"\n{_('command_style_question')}")
        print("1. Auto (智能选择)")
        print("2. Verbose (详细模式)")
        print("3. Concise (简洁模式)")
        print("4. Safe (安全模式)")
        
        try:
            choice = input(_("enter_choice") + ": ").strip()
            style_map = {'1': 'auto', '2': 'verbose', '3': 'concise', '4': 'safe'}
            style = style_map.get(choice, 'auto')
            self.config['user_preferences']['command_style'] = style
        except (EOFError, KeyboardInterrupt):
            print(_("setup_cancelled"))
            return
        
        # Save configuration
        self.save_config()
        print(f"\n{_('personalization_setup_complete')}")
        print(f"{_('config_location')}: {self.config_file}")
    
    def get_config_summary(self) -> Dict[str, Any]:
        """Get a summary of current configuration"""
        return {
            'config_file': str(self.config_file),
            'work_environment': self.config.get('personal_context', {}).get('work_environment'),
            'experience_level': self.config.get('personal_context', {}).get('experience_level'),
            'command_style': self.config.get('user_preferences', {}).get('command_style'),
            'history_enabled': self.config.get('command_history', {}).get('enabled'),
            'history_entries': len(self.config.get('command_history', {}).get('recent_commands', []))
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
