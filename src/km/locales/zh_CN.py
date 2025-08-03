#!/usr/bin/env python3
"""
Chinese (Simplified) localization for km
"""

MESSAGES = {
    # App info
    "app_name": "km - 中文命令行工具",
    "app_description": "将中文自然语言转换为 shell 命令并执行",
    
    # Usage
    "usage": "用法: km \"你的中文指令\"",
    "example_prefix": "示例:",
    "examples": [
        "km \"列出当前文件夹所有图片文件\"",
        "km \"查找包含python的文件\""
    ],
    
    # Status messages
    "user_instruction": "📝 用户指令",
    "searching": "🔍 正在发送请求……",
    "command_received": "✅ 获取到命令",
    "generated_command": "💻 生成命令",
    "command_meaning": "📋 命令含义",
    "safety_check": "🔒 安全检查",
    "executing_command": "🚀 执行命令",
    "command_success": "✅ 命令执行成功",
    "command_failed": "❌ 命令执行失败",
    "task_completed": "🎉 任务完成!",
    "task_failed": "😞 任务执行失败",
    "user_cancelled": "❌ 用户取消执行",
    "user_interrupted": "⚠️  用户中断执行",
    
    # Errors
    "error": "❌ 错误",
    "missing_openai": "请先安装 openai 库",
    "install_openai": "🔧 运行: pip install openai>=1.0.0",
    "missing_api_key": "请设置 API_KEY 环境变量",
    "api_key_instruction": "🔧 在 ~/.zshrc 中添加: export API_KEY='your-api-key'",
    "client_init_failed": "初始化客户端失败",
    "api_request_failed": "API请求失败",
    "api_response_error": "API响应异常",
    "no_valid_command": "未能获取到有效命令",
        "execution_error": "执行错误",
    
    # CLI帮助和版本信息
    "km_help": """km4sh - 跨平台自然语言转命令行工具

用法：
    km <自然语言描述>
    km --help | -h        显示此帮助信息
    km --version | -v     显示版本信息
    km --config | -c      打开配置管理菜单

示例：
    km 列出当前目录下的所有文件
    km 找出所有大于1MB的Python文件
    km 将documents文件夹压缩为backup.zip
    km 显示系统信息

更多信息请访问：https://github.com/km4sh/km4sh""",
    
    "operation_cancelled": "⚠️  用户取消操作",
    "unexpected_error": "❌ 意外错误：{error}",
    
    # Network/Proxy errors
    "proxy_config_error": "网络代理配置问题",
    "proxy_solution_1": "🔧 解决方案1: 安装代理支持: pip install httpx[socks] socksio",
    "proxy_solution_2": "🔧 解决方案2: 临时关闭代理测试:",
    "proxy_solution_2_cmd": "   unset http_proxy https_proxy all_proxy && km \"你的指令\"",
    "proxy_solution_3": "🔧 解决方案3: 在~/.zshrc中临时注释代理配置",
    
    # Safety messages
    "safe_command": "✅ 命令看起来安全",
    "empty_command": "❌ 空命令",
    "cannot_analyze": "❓ 无法分析空命令",
    "dangerous_command": "⚠️  检测到潜在危险命令，建议手动检查后执行",
    "confirm_dangerous": "🤔 仍要执行吗? (输入 'YES' 确认): ",
    "confirm_execution": "❓ 是否执行此命令? (y/N): ",
    
    # Safety warnings
    "warning_rm_root": "⚠️  递归删除根目录或重要目录",
    "warning_rm_all": "⚠️  递归删除所有文件",
    "warning_dd_device": "⚠️  直接写入设备文件",
    "warning_format_disk": "⚠️  格式化磁盘操作",
    "warning_background_process": "⚠️  后台运行可能的恶意进程",
    "warning_download_execute": "⚠️  下载并执行未知脚本",
    
    # Command analysis
    "analysis_find_files": "🔍 查找文件",
    "analysis_find_dirs": "🔍 查找文件夹",
    "analysis_list_detailed": "📋 详细列出文件",
    "analysis_list_files": "📋 列出文件",
    "analysis_delete_recursive": "🗑️  递归删除文件/文件夹",
    "analysis_delete_files": "🗑️  删除文件",  
    "analysis_move_rename": "📦 移动/重命名文件",
    "analysis_copy_recursive": "📋 递归复制文件夹",
    "analysis_copy_files": "📋 复制文件",
    "analysis_search_text": "🔍 搜索文本内容",
    "analysis_compress": "📦 压缩/解压文件",
    "analysis_zip": "📦 ZIP压缩/解压",
    "analysis_chmod": "🔐 修改文件权限",
    "analysis_chown": "👤 修改文件所有者",
    "analysis_mkdir": "📁 创建文件夹",
    "analysis_view_file": "📖 查看文件内容",
    "analysis_view_partial": "📖 查看文件头尾",
    "analysis_sort": "🔄 排序",
    "analysis_statistics": "📊 统计信息",
    "analysis_disk_usage": "📊 查看磁盘使用情况",
    "analysis_processes_all": "🖥️  查看所有进程",
    "analysis_processes": "🖥️  查看进程",
    "analysis_kill_process": "❌ 终止进程",
    "analysis_download": "⬇️  下载文件",
    "analysis_execute": "🔧 执行命令",
    
    # Platform-specific messages
    "platform_detected": "🖥️  检测到平台",
    "shell_detected": "🐚 检测到Shell",
    "platform_windows": "Windows",
    "platform_linux": "Linux", 
    "platform_macos": "macOS",
    "shell_cmd": "命令提示符 (CMD)",
    "shell_powershell": "PowerShell",
    "shell_bash": "Bash",
    "shell_zsh": "Zsh",
    "shell_fish": "Fish",
    "command_adapted": "✅ 命令已适配到当前平台",
    "cross_platform_support": "🌐 跨平台支持已启用",
    
    # Windows-specific warnings
    "warning_format_drive": "⚠️  格式化磁盘驱动器",
    "warning_registry_delete": "⚠️  删除注册表项",
    "warning_system_file": "⚠️  操作系统文件",
    "warning_user_delete": "⚠️  删除用户账户",
    
    # Command adaptation messages
    "adapting_command": "🔄 正在适配命令到当前平台...",
    "command_not_adaptable": "❌ 命令无法适配到当前平台",
    "platform_compatibility_check": "🔍 检查平台兼容性",
    
    # Privilege and sudo messages
    "running_as_root": "🔑 以root权限运行",
    "requires_sudo_privileges": "🔒 需要管理员权限",
    "requires_sudo_write_access": "📝 需要写入系统目录的权限",
    "no_sudo_required": "✅ 无需特殊权限",
    "sudo_not_available": "❌ sudo不可用",
    "sudo_required_notice": "⚠️  此命令需要管理员权限执行",
    "reason": "原因",
    "original_command": "原始命令",
    "sudo_command": "sudo命令",
    "confirm_sudo": "🤔 是否使用sudo执行? (输入 'YES' 确认): ",
    "sudo_execution_cancelled": "❌ 用户取消sudo执行",
    "interactive_command_notice": "🔄 交互式命令执行中...",
    
    # Proxy management messages
    "testing_connectivity": "🌐 测试网络连接...",
    "testing_direct_connection": "🔗 测试直连...",
    "testing_proxy_connection": "🔄 测试代理连接...",
    "direct_connection_ok": "✅ 直连正常",
    "direct_connection_failed": "❌ 直连失败",
    "testing_proxy": "测试代理",
    "proxy_working": "代理正常",
    "proxy_not_working": "代理不工作",
    "recommend_direct_connection": "建议使用直连（无需代理）",
    "recommend_disable_proxy": "建议临时禁用代理",
    "recommend_keep_proxy": "建议保持当前代理设置",
    "proxy_causing_issues": "代理可能导致连接问题",
    "suggest_unset_proxy": "建议临时取消代理设置",
    "both_connections_working": "直连和代理都正常工作",
    "connection_issues_detected": "检测到连接问题",
    "check_network_settings": "请检查网络设置",
    "try_different_proxy": "尝试使用不同的代理设置",
    "proxy_temporarily_disabled": "代理已临时禁用",
    "proxy_settings_maintained": "保持当前代理设置",
    "proxy_auto_detection": "🔍 自动检测最佳网络配置",
    "network_recommendation": "网络建议",
    
    # Confirmation messages
    "dangerous_command_warning": "⚠️  检测到潜在危险命令，建议手动检查后执行",
    "confirm_dangerous_command": "🤔 仍要执行吗? (输入 'YES' 确认):",
    "confirm_execution": "❓ 是否执行此命令? (y/N):",
    
    # API Key management
    "api_key_prompt": "🔑 请输入您的API密钥:",
    "api_key_saved": "✅ API密钥已保存到配置文件",
    "api_key_save_failed": "❌ API密钥保存失败",
    "api_key_required": "首次运行需要配置API密钥",
    "deepseek_api_setup": "💡 使用DeepSeek API - 请在 https://platform.deepseek.com 获取API key",
    "volcengine_api_setup": "💡 使用火山引擎API - 请在火山引擎控制台获取ARK_API_KEY",
    
    # Personalization messages
    "config_load_error": "❌ 配置文件加载失败，使用默认设置",
    "config_save_error": "❌ 配置文件保存失败",
    "personalization_wizard_start": "🎯 km 个性化设置向导",
    "work_environment_question": "请选择您的工作环境",
    "experience_level_question": "请选择您的经验水平",
    "command_style_question": "请选择您偏好的命令风格",
    "enter_choice": "请输入选择",
    "setup_cancelled": "设置已取消",
    "personalization_setup_complete": "✅ 个性化设置完成！",
    "config_location": "配置文件位置",
    "personalized_prompt_applied": "🎯 已应用个性化提示",
    "personalized_prompt_applied_no_emoji": "已应用个性化提示",
    
    # Custom prompts messages
    "custom_prompt_question": "自定义提示符设置",
    "custom_prompt_description": "您可以添加自定义的提示符来改进命令生成效果（追加模式，不会替换基础提示符）",
    "custom_prompt_examples": "例如：'优先使用长参数名'、'避免使用rm命令'、'倾向于使用git命令'等",
    "custom_prompt_wizard_start": "🎯 自定义提示符设置向导", 
    "custom_prompt_options": "请选择操作",
    "add_custom_prompt_instruction": "请输入要添加的自定义提示符",
    "custom_prompt_added": "自定义提示符已添加",
    "empty_prompt_ignored": "空提示符已忽略",
    "no_custom_prompts": "当前没有自定义提示符",
    "select_prompt_to_remove": "请选择要删除的提示符",
    "custom_prompt_removed": "自定义提示符已删除",
    "confirm_clear_prompts": "确认清除所有自定义提示符吗？",
    "all_prompts_cleared": "所有自定义提示符已清除",
    "operation_cancelled": "操作已取消",
    "current_custom_prompts": "当前自定义提示符",
    "invalid_choice": "无效选择",
    
    # API配置相关消息
    "using_api": "使用 {provider} API",
    "response_time": "响应时间: {time:.2f}s",
    "provider_deepseek": "DeepSeek",
    "provider_volcengine": "火山引擎/豆包",
    "config_command_help": "配置管理",
    "api_provider_config": "API提供商配置",
    "current_provider": "当前提供商",
    "provider_status": "提供商状态",
    "api_key_status": "API密钥状态",
    "configured": "已配置",
    "not_configured": "未配置",
    "set_as_current": "设为当前",
    "enter_api_key": "请输入API密钥",
    "api_key_prompt": "API密钥（本地存储，请放心输入）",
    "api_key_saved": "✅ API密钥已保存",
    "api_key_removed": "✅ API密钥已删除",
    "provider_changed": "✅ 提供商已切换到",
    "invalid_provider": "❌ 无效的提供商",
    "api_key_empty": "❌ API密钥不能为空",
    "config_menu_title": "🔧 km4sh 配置菜单",
    "config_options": [
        "API提供商设置",
        "个性化配置",
        "查看当前配置",
        "测试API连接",
        "退出"
    ],
    "test_api_connection": "测试API连接",
    "api_test_success": "✅ API连接测试成功",
    "api_test_failed": "❌ API连接测试失败",
    "no_api_key_configured": "❌ 当前提供商未配置API密钥",
    "api_provider_menu": "选择API提供商",
    "available_providers": [
        "DeepSeek (deepseek-chat)",
        "火山引擎/豆包 (doubao-seed-1-6-flash)",
        "返回上级菜单"
    ],
    "provider_deepseek": "DeepSeek",
    "provider_volcengine": "火山引擎",
    "current_config_title": "📋 当前配置状态",
    "base_url": "API地址",
    "model_name": "模型名称",
    "personalization_menu": "个性化配置菜单",
    "provider_options": "选项",
    "set_update_api_key": "设置/更新 API Key",
    "delete_api_key": "删除 API Key",
    "set_as_current_provider": "设为当前提供商",
    "test_connection": "测试连接",
    "back_to_menu": "返回",
    "confirm_delete_api_key": "确认删除 {provider} 的API密钥? (y/N)",
    "press_enter_continue": "按回车键继续...",
    "feature_coming_soon": "此功能将在后续版本中实现...",
    "no_api_key_detected": "检测到您还没有配置API密钥。请选择一个API提供商并输入密钥：",
    "deepseek_recommended": "DeepSeek (推荐)",
    "volcengine_doubao": "火山引擎/豆包",
    "enter_provider_api_key": "请输入 {provider} 的API密钥：",
    "basic_preferences_setup": "基本个人偏好设置",
    "current_work_env": "当前工作环境",
    "current_experience": "当前经验水平",
    "not_set": "未设置",
    "choose_work_environment": "选择工作环境",
    "developer_programmer": "Developer/Programmer (开发者)",
    "system_administrator": "System Administrator (系统管理员)",
    "student_learner": "Student/Learner (学生/学习者)",
    "data_scientist": "Data Scientist (数据科学家)",
    "general_user": "General User (普通用户)",
    "other": "Other (其他)",
    "keep_current_setting": "保持当前设置",
    "work_env_set_to": "工作环境已设置为",
    "choose_experience_level": "选择经验水平",
    "beginner_detailed": "Beginner (初学者) - 详细说明和安全提示",
    "intermediate_balanced": "Intermediate (中级) - 平衡的详细程度",
    "expert_advanced": "Expert (专家) - 高级命令和简洁输出",
    "experience_set_to": "经验水平已设置为",
    "basic_preferences_saved": "基本偏好设置已保存",
    "save_config_failed": "保存配置失败",
    "command_style_setup": "命令输出风格设置",
    "current_command_style": "当前命令风格",
    "current_explanation_level": "当前说明详细程度",
    "auto_confirm_safe_commands": "自动确认安全命令",
    "yes": "是",
    "no": "否",
    "choose_command_style": "选择命令风格",
    "auto_intelligent": "Auto (自动) - 智能选择最合适的命令格式",
    "verbose_detailed": "Verbose (详细) - 包含完整参数说明的详细命令",
    "concise_simple": "Concise (简洁) - 使用最简单的命令形式",
    "safe_priority": "Safe (安全) - 优先选择最安全的命令",
    "command_style_set_to": "命令风格已设置为",
    "choose_explanation_level": "选择说明详细程度",
    "brief_minimal": "Brief (简要) - 最少的说明信息",
    "medium_balanced": "Medium (中等) - 平衡的说明信息",
    "detailed_complete": "Detailed (详细) - 完整的说明和解释",
    "explanation_level_set_to": "说明详细程度已设置为",
    "auto_confirm_setting": "自动确认安全命令 (跳过确认提示)",
    "yes_auto_execute": "是 - 自动执行被认为安全的命令",
    "no_always_ask": "否 - 总是询问确认",
    "auto_confirm_enabled": "已启用自动确认安全命令",
    "auto_confirm_disabled": "已禁用自动确认，将总是询问",
    "command_style_settings_saved": "命令风格设置已保存",
    "detailed_personalization_config": "详细个性化配置",
    "personal_background": "个人背景",
    "user_preferences": "用户偏好",
    "custom_prompts": "自定义提示",
    "command_history": "命令历史",
    "common_tasks": "常用任务",
    "avoid_commands": "避免命令",
    "preferred_language": "首选语言",
    "preferred_shell": "首选Shell",
    "no_custom_prompts_set": "无自定义提示",
    "history_enabled": "启用",
    "history_disabled": "禁用",
    "max_entries": "最大条目数",
    "current_entries": "当前条目数",
    "config_file": "配置文件",
    
    # Execution confirmation messages
    "auto_executing_safe_command": "🚀 检测到安全命令，自动执行中...",
    
    # Personalization menu options
    "items": "个",
    "options": "选项",
    "full_personalization_wizard": "完整个性化设置向导",
    "setup_work_env_experience": "设置工作环境和经验水平",
    "setup_command_output_style": "设置命令输出风格",
    "manage_custom_prompts": "管理自定义提示",
    "view_full_configuration": "查看完整配置",
    "back_to_main_menu": "返回主菜单",
    
    # Personalization system prompt context messages
    "user_work_env_context": "用户工作环境: {work_env}",
    "experience_level_context": "经验水平: {experience}",
    "command_style_preference_context": "命令风格偏好: {style}",
    "common_tasks_context": "常用任务类型: {tasks}",
    "avoid_commands_context": "避免使用的命令: {commands}",
    "user_personalization_settings": "用户个性化设置",
    "personalization_notice": "注意: 以上是用户的个性化需求，请在生成命令时考虑这些偏好。但是，仍然必须遵循原始要求：只输出一行完整的shell命令，不要添加任何解释、注释或额外文本。",
    
    # Experience level descriptions
    "experience_beginner": "初学者 - 提供详细说明和安全提示",
    "experience_intermediate": "中级用户 - 提供平衡的详细程度",
    "experience_expert": "专家用户 - 可以使用高级命令",
    
    # Command style descriptions
    "command_style_verbose": "详细模式 - 包含完整参数说明",
    "command_style_concise": "简洁模式 - 使用最简单的命令形式",
    "command_style_safe": "安全模式 - 优先选择最安全的命令",
    
    # Work environment options
    "developer_programmer": "开发者/程序员",
    "system_administrator": "系统管理员",
    "student_learner": "学生/学习者",
    "data_scientist": "数据科学家",
    "general_user": "普通用户",
    "other": "其他",
    
    # Experience level options
    "beginner": "初学者",
    "intermediate": "中级用户",
    "expert": "专家用户",
    
    # Custom prompt options
    "add_new_custom_prompt": "添加新的自定义提示",
    "remove_existing_custom_prompt": "删除现有自定义提示",
    "clear_all_custom_prompts": "清除所有自定义提示",
    "list_all_custom_prompts": "列出所有自定义提示",
    "exit": "退出",
    
    # Custom prompt wizard messages
    "enter_custom_prompt_instructions": "输入自定义提示补充 (每行一个，空行结束):",
    "added_custom_prompts": "已添加 {count} 个自定义提示补充",
    "current_custom_prompts": "当前自定义提示",
    
    # Command style auto option
    "command_style_auto": "Auto (自动) - 智能选择最合适的命令格式",
    
    # Command retry and error fix messages
    "command_error_detected": "检测到命令执行错误",
    "offer_retry_with_fix": "是否需要基于错误信息重新生成修复后的命令？",
    "retry_command_question": "重新生成修复后的命令",
    "analyzing_error_and_fixing": "正在分析错误并生成修复方案...",
    "failed_to_initialize_client": "无法初始化客户端",
    "failed_to_generate_fix": "无法生成修复方案",
    "suggested_fix": "建议的修复命令",
    "execute_fixed_command": "执行修复后的命令",
    "retry_failed": "重试失败",
    
    # System prompt templates
    "system_prompt_intro_zh": "你是一个跨平台shell命令专家。用户会给你中文指令，你需要输出对应的shell命令。",
    "system_info_label": "系统信息：",
    "requirements_label": "要求：",
    "requirement_1": "只输出一行完整的shell命令",
    "requirement_2": "如果需要多个命令，用适当的连接符连接（Windows用 & 或 &&，Unix用 &&）",
    "requirement_3": "不要添加任何解释、注释或额外文本",
    "requirement_4": "根据当前操作系统生成对应的命令：",
    "requirement_4_windows_cmd": "Windows CMD: 使用 dir, del, copy, move 等命令",
    "requirement_4_windows_ps": "Windows PowerShell: 使用 Get-ChildItem, Remove-Item, Copy-Item 等命令",
    "requirement_4_unix": "Linux/macOS: 使用 ls, rm, cp, mv 等命令",
    "requirement_5": "如果指令模糊，选择最安全的命令",
    "requirement_6": "只输出命令，不要其他内容",
    "example_label": "例子：",
    "example_input": "输入：列出当前目录所有图片文件",
    "example_output_cmd": "Windows CMD输出：dir *.jpg *.jpeg *.png *.gif *.bmp",
    "example_output_ps": "Windows PS输出：Get-ChildItem -Include *.jpg,*.jpeg,*.png,*.gif,*.bmp",
    "example_output_unix": "Linux/macOS输出：find . -maxdepth 1 -type f \\( -iname \"*.jpg\" -o -iname \"*.jpeg\" -o -iname \"*.png\" -o -iname \"*.gif\" -o -iname \"*.bmp\" \\)",
    
    # Error fix instruction templates
    "fix_intro": "刚才执行的命令出现了错误，请根据错误信息修复这个命令：",
    "original_command_label": "原始命令:",
    "error_info_label": "错误信息:",
    "fix_requirements_label": "请生成一个修复后的命令，要求：",
    "fix_req_1": "分析错误原因（参数错误、语法错误等）",
    "fix_req_2": "只输出修复后的命令，不要解释",
    "fix_req_3": "确保命令在当前系统环境下可以正确执行",
    "fix_req_4": "如果是参数错误，使用正确的参数格式",
    "fix_req_5": "如果是命令不存在，提供替代命令",
}