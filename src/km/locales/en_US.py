#!/usr/bin/env python3
"""
English localization for km
"""

MESSAGES = {
    # App info
    "app_name": "km - Natural Language Command Tool",
    "app_description": "Convert natural language to shell commands and execute",
    
    # Usage
    "usage": "Usage: km \"your instruction\"",
    "example_prefix": "Examples:",
    "examples": [
        "km \"list all image files in current folder\"",
        "km \"find files containing python\""
    ],
    
    # Status messages
    "user_instruction": "📝 User instruction",
    "searching": "🔍 Sending request...",
    "command_received": "✅ Command received",
    "generated_command": "💻 Generated command",
    "command_meaning": "📋 Command meaning",
    "safety_check": "🔒 Safety check",
    "executing_command": "🚀 Executing command",
    "command_success": "✅ Command executed successfully",
    "command_failed": "❌ Command execution failed",
    "task_completed": "🎉 Task completed!",
    "task_failed": "😞 Task execution failed",
    "user_cancelled": "❌ User cancelled execution",
    "user_interrupted": "⚠️  User interrupted execution",
    
    # Errors
    "error": "❌ Error",
    "missing_openai": "Please install openai library first",
    "install_openai": "🔧 Run: pip install openai>=1.0.0",
    "missing_api_key": "Please set API_KEY environment variable",
    "api_key_instruction": "🔧 Add to ~/.zshrc: export API_KEY='your-api-key'",
    "client_init_failed": "Failed to initialize client",
    "api_request_failed": "API request failed",
    "api_response_error": "API response error",
    "no_valid_command": "Failed to get valid command",
    "execution_error": "Execution error",
    
    # CLI help and version
    "km_help": """km4sh - Cross-platform natural language to shell command tool

Usage:
    km <natural language description>
    km --help | -h        Show this help message
    km --version | -v     Show version information
    km --config | -c      Open configuration management menu

Examples:
    km list all files in current directory
    km find all Python files larger than 1MB
    km compress folder documents to backup.zip
    km show system information

For more information, visit: https://github.com/km4sh/km4sh""",
    
    "operation_cancelled": "⚠️  Operation cancelled by user",
    "unexpected_error": "❌ Unexpected error: {error}",
    
    # Network/Proxy errors
    "proxy_config_error": "Network proxy configuration issue",
    "proxy_solution_1": "🔧 Solution 1: Install proxy support: pip install httpx[socks] socksio",
    "proxy_solution_2": "🔧 Solution 2: Temporarily disable proxy for testing:",
    "proxy_solution_2_cmd": "   unset http_proxy https_proxy all_proxy && km \"your instruction\"",
    "proxy_solution_3": "🔧 Solution 3: Temporarily comment proxy config in ~/.zshrc",
    
    # Safety messages
    "safe_command": "✅ Command looks safe",
    "empty_command": "❌ Empty command",
    "cannot_analyze": "❓ Cannot analyze empty command",
    "dangerous_command": "⚠️  Potentially dangerous command detected, manual review recommended",
    "confirm_dangerous": "🤔 Still want to execute? (type 'YES' to confirm): ",
    "confirm_execution": "❓ Execute this command? (y/N): ",
    
    # Safety warnings
    "warning_rm_root": "⚠️  Recursive deletion of root or important directories",
    "warning_rm_all": "⚠️  Recursive deletion of all files",
    "warning_dd_device": "⚠️  Direct write to device file",
    "warning_format_disk": "⚠️  Disk formatting operation",
    "warning_background_process": "⚠️  Background execution of potentially malicious process",
    "warning_download_execute": "⚠️  Download and execute unknown script",
    
    # Command analysis
    "analysis_find_files": "🔍 Find files",
    "analysis_find_dirs": "🔍 Find directories",
    "analysis_list_detailed": "📋 List files in detail",
    "analysis_list_files": "📋 List files",
    "analysis_delete_recursive": "🗑️  Recursively delete files/folders",
    "analysis_delete_files": "🗑️  Delete files",
    "analysis_move_rename": "📦 Move/rename files",
    "analysis_copy_recursive": "📋 Recursively copy folders",
    "analysis_copy_files": "📋 Copy files",
    "analysis_search_text": "🔍 Search text content",
    "analysis_compress": "📦 Compress/decompress files",
    "analysis_zip": "📦 ZIP compression/decompression",
    "analysis_chmod": "🔐 Modify file permissions",
    "analysis_chown": "👤 Modify file owner",
    "analysis_mkdir": "📁 Create folder",
    "analysis_view_file": "📖 View file content",
    "analysis_view_partial": "📖 View file head/tail",
    "analysis_sort": "🔄 Sort",
    "analysis_statistics": "📊 Statistics",
    "analysis_disk_usage": "📊 Check disk usage",
    "analysis_processes_all": "🖥️  View all processes",
    "analysis_processes": "🖥️  View processes",
    "analysis_kill_process": "❌ Kill process",
    "analysis_download": "⬇️  Download file",
    "analysis_execute": "🔧 Execute command",
    
    # Platform-specific messages
    "platform_detected": "🖥️  Platform detected",
    "shell_detected": "🐚 Shell detected", 
    "platform_windows": "Windows",
    "platform_linux": "Linux",
    "platform_macos": "macOS", 
    "shell_cmd": "Command Prompt (CMD)",
    "shell_powershell": "PowerShell",
    "shell_bash": "Bash",
    "shell_zsh": "Zsh", 
    "shell_fish": "Fish",
    "command_adapted": "✅ Command adapted to current platform",
    "cross_platform_support": "🌐 Cross-platform support enabled",
    
    # Windows-specific warnings
    "warning_format_drive": "⚠️  Format disk drive",
    "warning_registry_delete": "⚠️  Delete registry entry",
    "warning_system_file": "⚠️  System file operation",
    "warning_user_delete": "⚠️  Delete user account",
    
    # Command adaptation messages
    "adapting_command": "🔄 Adapting command to current platform...",
    "command_not_adaptable": "❌ Command cannot be adapted to current platform",
    "platform_compatibility_check": "🔍 Checking platform compatibility",
    
    # Privilege and sudo messages
    "running_as_root": "🔑 Running as root",
    "requires_sudo_privileges": "🔒 Requires administrator privileges",
    "requires_sudo_write_access": "📝 Requires permission to write to system directories",
    "no_sudo_required": "✅ No special privileges required",
    "sudo_not_available": "❌ sudo is not available",
    "sudo_required_notice": "⚠️  This command requires administrator privileges",
    "reason": "Reason",
    "original_command": "Original command",
    "sudo_command": "Sudo command",
    "confirm_sudo": "🤔 Execute with sudo? (type 'YES' to confirm): ",
    "sudo_execution_cancelled": "❌ User cancelled sudo execution",
    "interactive_command_notice": "🔄 Executing interactive command...",
    
    # Proxy management messages
    "testing_connectivity": "🌐 Testing network connectivity...",
    "testing_direct_connection": "🔗 Testing direct connection...",
    "testing_proxy_connection": "🔄 Testing proxy connection...",
    "direct_connection_ok": "✅ Direct connection working",
    "direct_connection_failed": "❌ Direct connection failed",
    "testing_proxy": "Testing proxy",
    "proxy_working": "Proxy working",
    "proxy_not_working": "Proxy not working",
    "recommend_direct_connection": "Recommend using direct connection (no proxy needed)",
    "recommend_disable_proxy": "Recommend temporarily disabling proxy",
    "recommend_keep_proxy": "Recommend keeping current proxy settings",
    "proxy_causing_issues": "Proxy may be causing connection issues",
    "suggest_unset_proxy": "Suggest temporarily unsetting proxy",
    "both_connections_working": "Both direct and proxy connections working",
    "connection_issues_detected": "Connection issues detected",
    "check_network_settings": "Please check network settings",
    "try_different_proxy": "Try using different proxy settings",
    "proxy_temporarily_disabled": "Proxy temporarily disabled",
    "proxy_settings_maintained": "Current proxy settings maintained",
    "proxy_auto_detection": "🔍 Auto-detecting optimal network configuration",
    "network_recommendation": "Network recommendation",
    
    # Confirmation messages
    "dangerous_command_warning": "⚠️  Potentially dangerous command detected, please check manually before execution",
    "confirm_dangerous_command": "🤔 Still want to execute? (Type 'YES' to confirm):",
    "confirm_execution": "❓ Execute this command? (y/N):",
    
    # API Key management
    "api_key_prompt": "🔑 Please enter your API key:",
    "api_key_saved": "✅ API key saved to configuration file",
    "api_key_save_failed": "❌ Failed to save API key",
    "api_key_required": "API key configuration required for first run",
    "deepseek_api_setup": "💡 Using DeepSeek API - Get your API key at https://platform.deepseek.com",
    "volcengine_api_setup": "💡 Using Volcengine API - Get your ARK_API_KEY from Volcengine console",
    
    # Personalization messages
    "config_load_error": "❌ Failed to load config file, using defaults",
    "config_save_error": "❌ Failed to save config file",
    "personalization_wizard_start": "🎯 km Personalization Setup Wizard",
    "work_environment_question": "Please select your work environment",
    "experience_level_question": "Please select your experience level",
    "command_style_question": "Please select your preferred command style",
    "enter_choice": "Enter your choice",
    "setup_cancelled": "Setup cancelled",
    "personalization_setup_complete": "✅ Personalization setup complete!",
    "config_location": "Config file location",
    "personalized_prompt_applied": "🎯 Personalized prompt applied",
    "personalized_prompt_applied_no_emoji": "Personalized prompt applied",
    
    # Custom prompts messages
    "custom_prompt_question": "Custom Prompt Setup",
    "custom_prompt_description": "You can add custom prompt additions to improve command generation (append mode, won't replace base prompts)",
    "custom_prompt_examples": "Examples: 'Prefer long parameter names', 'Avoid rm commands', 'Prefer git commands', etc.",
    "custom_prompt_wizard_start": "🎯 Custom Prompt Setup Wizard",
    "custom_prompt_options": "Please select an operation",
    "add_custom_prompt_instruction": "Enter the custom prompt to add",
    "custom_prompt_added": "Custom prompt added",
    "empty_prompt_ignored": "Empty prompt ignored",
    "no_custom_prompts": "No custom prompts currently set",
    "select_prompt_to_remove": "Select the prompt to remove",
    "custom_prompt_removed": "Custom prompt removed", 
    "confirm_clear_prompts": "Confirm clearing all custom prompts?",
    "all_prompts_cleared": "All custom prompts cleared",
    "operation_cancelled": "Operation cancelled",
    "current_custom_prompts": "Current custom prompts",
    "invalid_choice": "Invalid choice",
    
    # API configuration messages
    "using_api": "using {provider} API",
    "response_time": "response time: {time:.2f}s",
    "provider_deepseek": "DeepSeek", 
    "provider_volcengine": "Volcengine/Doubao",
    "config_command_help": "Configuration management",
    "api_provider_config": "API provider configuration",
    "current_provider": "Current provider",
    "provider_status": "Provider status",
    "api_key_status": "API key status",
    "configured": "Configured",
    "not_configured": "Not configured",
    "set_as_current": "Set as current",
    "enter_api_key": "Enter API key",
    "api_key_prompt": "API key (stored locally, safe to enter)",
    "api_key_saved": "✅ API key saved",
    "api_key_removed": "✅ API key removed",
    "provider_changed": "✅ Provider switched to",
    "invalid_provider": "❌ Invalid provider",
    "api_key_empty": "❌ API key cannot be empty",
    "config_menu_title": "🔧 km4sh Configuration Menu",
    "config_options": [
        "API provider settings",
        "Personalization settings",
        "View current configuration",
        "Test API connection",
        "Exit"
    ],
    "test_api_connection": "Test API connection",
    "api_test_success": "✅ API connection test successful",
    "api_test_failed": "❌ API connection test failed",
    "no_api_key_configured": "❌ No API key configured for current provider",
    "api_provider_menu": "Select API provider",
    "available_providers": [
        "DeepSeek (deepseek-chat)",
        "Volcengine/Doubao (doubao-seed-1-6-flash)",
        "Back to main menu"
    ],
    "provider_deepseek": "DeepSeek",
    "provider_volcengine": "Volcengine",
    "current_config_title": "📋 Current Configuration Status",
    "base_url": "API URL",
    "model_name": "Model Name",
    "personalization_menu": "Personalization settings menu",
    "provider_options": "Options",
    "set_update_api_key": "Set/Update API Key",
    "delete_api_key": "Delete API Key",
    "set_as_current_provider": "Set as current provider",
    "test_connection": "Test connection",
    "back_to_menu": "Back",
    "confirm_delete_api_key": "Confirm delete API key for {provider}? (y/N)",
    "press_enter_continue": "Press Enter to continue...",
    "feature_coming_soon": "This feature will be implemented in future versions...",
    "no_api_key_detected": "No API key configured. Please select an API provider and enter your key:",
    "deepseek_recommended": "DeepSeek (Recommended)",
    "volcengine_doubao": "Volcengine/Doubao",
    "enter_provider_api_key": "Enter API key for {provider}:",
    "basic_preferences_setup": "Basic Personal Preferences Setup",
    "current_work_env": "Current work environment",
    "current_experience": "Current experience level",
    "not_set": "Not set",
    "choose_work_environment": "Choose work environment",
    "developer_programmer": "Developer/Programmer",
    "system_administrator": "System Administrator",
    "student_learner": "Student/Learner",
    "data_scientist": "Data Scientist",
    "general_user": "General User",
    "other": "Other",
    "keep_current_setting": "Keep current setting",
    "work_env_set_to": "Work environment set to",
    "choose_experience_level": "Choose experience level",
    "beginner_detailed": "Beginner - detailed explanations and safety tips",
    "intermediate_balanced": "Intermediate - balanced detail level",
    "expert_advanced": "Expert - advanced commands and concise output",
    "experience_set_to": "Experience level set to",
    "basic_preferences_saved": "Basic preferences saved",
    "save_config_failed": "Failed to save configuration",
    "command_style_setup": "Command Output Style Setup",
    "current_command_style": "Current command style",
    "current_explanation_level": "Current explanation level",
    "auto_confirm_safe_commands": "Auto-confirm safe commands",
    "yes": "Yes",
    "no": "No",
    "choose_command_style": "Choose command style",
    "auto_intelligent": "Auto - intelligently choose the most appropriate command format",
    "verbose_detailed": "Verbose - detailed commands with full parameter explanations",
    "concise_simple": "Concise - use simplest command forms",
    "safe_priority": "Safe - prioritize safest commands",
    "command_style_set_to": "Command style set to",
    "choose_explanation_level": "Choose explanation level",
    "brief_minimal": "Brief - minimal explanation information",
    "medium_balanced": "Medium - balanced explanation information",
    "detailed_complete": "Detailed - complete explanations and descriptions",
    "explanation_level_set_to": "Explanation level set to",
    "auto_confirm_setting": "Auto-confirm safe commands (skip confirmation prompts)",
    "yes_auto_execute": "Yes - automatically execute commands deemed safe",
    "no_always_ask": "No - always ask for confirmation",
    "auto_confirm_enabled": "Auto-confirm for safe commands enabled",
    "auto_confirm_disabled": "Auto-confirm disabled, will always ask",
    "command_style_settings_saved": "Command style settings saved",
    "detailed_personalization_config": "Detailed Personalization Configuration",
    "personal_background": "Personal Background",
    "user_preferences": "User Preferences",
    "custom_prompts": "Custom Prompts",
    "command_history": "Command History", 
    "common_tasks": "Common tasks",
    "avoid_commands": "Avoid commands",
    "preferred_language": "Preferred language",
    "preferred_shell": "Preferred shell",
    "no_custom_prompts_set": "No custom prompts set",
    "history_enabled": "Enabled",
    "history_disabled": "Disabled",
    "max_entries": "Max entries",
    "current_entries": "Current entries",
    "config_file": "Config file",
    
    # Execution confirmation messages
    "auto_executing_safe_command": "🚀 Safe command detected, auto-executing...",
    
    # Personalization menu options
    "items": "items",
    "options": "Options",
    "full_personalization_wizard": "Full personalization setup wizard",
    "setup_work_env_experience": "Setup work environment and experience level",
    "setup_command_output_style": "Setup command output style",
    "manage_custom_prompts": "Manage custom prompts",
    "view_full_configuration": "View full configuration",
    "back_to_main_menu": "Back to main menu",
    
    # Personalization system prompt context messages
    "user_work_env_context": "User work environment: {work_env}",
    "experience_level_context": "Experience level: {experience}",
    "command_style_preference_context": "Command style preference: {style}",
    "common_tasks_context": "Common task types: {tasks}",
    "avoid_commands_context": "Commands to avoid: {commands}",
    "user_personalization_settings": "User Personalization Settings",
    "personalization_notice": "Note: The above are user's personalized requirements. Please consider these preferences when generating commands. However, you must still follow the original requirements: output only one complete shell command line, without any explanations, comments, or extra text.",
    
    # Experience level descriptions
    "experience_beginner": "beginner - provide detailed explanations and safety tips",
    "experience_intermediate": "intermediate - provide balanced detail level",
    "experience_expert": "expert - can use advanced commands",
    
    # Command style descriptions
    "command_style_verbose": "verbose - include full parameter explanations",
    "command_style_concise": "concise - use simplest command forms",
    "command_style_safe": "safe - prioritize safest commands",
    
    # Work environment options
    "developer_programmer": "Developer/Programmer",
    "system_administrator": "System Administrator",
    "student_learner": "Student/Learner",
    "data_scientist": "Data Scientist",
    "general_user": "General User",
    "other": "Other",
    
    # Experience level options
    "beginner": "Beginner",
    "intermediate": "Intermediate",
    "expert": "Expert",
    
    # Custom prompt options
    "add_new_custom_prompt": "Add new custom prompt",
    "remove_existing_custom_prompt": "Remove existing custom prompt",
    "clear_all_custom_prompts": "Clear all custom prompts",
    "list_all_custom_prompts": "List all custom prompts",
    "exit": "Exit",
    
    # Custom prompt wizard messages
    "enter_custom_prompt_instructions": "Enter custom prompt additions (one per line, empty line to finish):",
    "added_custom_prompts": "Added {count} custom prompt additions",
    "current_custom_prompts": "Current custom prompts",
    
    # Command style auto option
    "command_style_auto": "Auto - intelligently choose the most appropriate command format",
    
    # Command retry and error fix messages
    "command_error_detected": "Command execution error detected",
    "offer_retry_with_fix": "Would you like to regenerate a fixed command based on the error message?",
    "retry_command_question": "Regenerate fixed command",
    "analyzing_error_and_fixing": "Analyzing error and generating fix...",
    "failed_to_initialize_client": "Failed to initialize client",
    "failed_to_generate_fix": "Failed to generate fix",
    "suggested_fix": "Suggested fix",
    "execute_fixed_command": "Execute fixed command",
    "retry_failed": "Retry failed",
    
    # System prompt templates
    "system_prompt_intro_en": "You are a cross-platform shell command expert. Users will give you instructions in natural language, and you need to output the corresponding shell command.",
    "system_info_label": "System Information:",
    "requirements_label": "Requirements:",
    "requirement_1": "Output only one complete shell command line",
    "requirement_2": "If multiple commands are needed, connect them with appropriate connectors (Windows: & or &&, Unix: &&)",
    "requirement_3": "Do not add any explanations, comments, or extra text",
    "requirement_4": "Generate commands based on the current operating system:",
    "requirement_4_windows_cmd": "Windows CMD: Use dir, del, copy, move commands",
    "requirement_4_windows_ps": "Windows PowerShell: Use Get-ChildItem, Remove-Item, Copy-Item commands",
    "requirement_4_unix": "Linux/macOS: Use ls, rm, cp, mv commands",
    "requirement_5": "If the instruction is ambiguous, choose the safest command",
    "requirement_6": "Output only the command, nothing else",
    "example_label": "Example:",
    "example_input": "Input: list all image files in current directory",
    "example_output_cmd": "Windows CMD Output: dir *.jpg *.jpeg *.png *.gif *.bmp",
    "example_output_ps": "Windows PS Output: Get-ChildItem -Include *.jpg,*.jpeg,*.png,*.gif,*.bmp",
    "example_output_unix": "Linux/macOS Output: find . -maxdepth 1 -type f \\( -iname \"*.jpg\" -o -iname \"*.jpeg\" -o -iname \"*.png\" -o -iname \"*.gif\" -o -iname \"*.bmp\" \\)",
    
    # Error fix instruction templates
    "fix_intro": "The previous command failed with an error. Please fix the command based on the error message:",
    "original_command_label": "Original command:",
    "error_info_label": "Error message:",
    "fix_requirements_label": "Please generate a fixed command with the following requirements:",
    "fix_req_1": "Analyze the error cause (parameter error, syntax error, etc.)",
    "fix_req_2": "Output only the fixed command, no explanations",
    "fix_req_3": "Ensure the command works correctly in the current system environment",
    "fix_req_4": "If it's a parameter error, use the correct parameter format",
    "fix_req_5": "If the command doesn't exist, provide an alternative command",
}
