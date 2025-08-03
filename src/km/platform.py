#!/usr/bin/env python3
"""
Cross-platform shell support for km
Supports Windows CMD, PowerShell, Linux, and macOS
"""

import os
import platform
import subprocess
import sys
from typing import Dict, List, Tuple, Optional
from .i18n import _

class ShellPlatform:
    """Cross-platform shell handler"""
    
    def __init__(self):
        self.system = platform.system().lower()
        self.shell_type = self._detect_shell()
        self.is_windows = self.system == 'windows'
        self.is_macos = self.system == 'darwin'
        self.is_linux = self.system == 'linux'
    
    def _detect_shell(self) -> str:
        """Detect current shell environment"""
        if self.system == 'windows':
            # Check if running in PowerShell
            if 'POWERSHELL' in os.environ.get('PSModulePath', '').upper():
                return 'powershell'
            elif os.environ.get('COMSPEC', '').lower().endswith('powershell.exe'):
                return 'powershell'
            else:
                return 'cmd'
        else:
            # Unix-like systems (Linux, macOS)
            shell = os.environ.get('SHELL', '/bin/bash')
            if 'zsh' in shell:
                return 'zsh'
            elif 'bash' in shell:
                return 'bash'
            elif 'fish' in shell:
                return 'fish'
            else:
                return 'bash'  # Default fallback
    
    def get_system_info(self) -> Dict[str, str]:
        """Get system information"""
        # Capitalize system name for consistency with tests
        system_name = self.system.capitalize()
        if system_name == 'Darwin':
            system_name = 'Darwin'  # Keep Darwin as is for macOS
        
        return {
            'system': system_name,
            'shell': self.shell_type,
            'platform': platform.platform(),
            'python_version': sys.version.split()[0],
            'architecture': platform.architecture()[0]
        }
    
    def get_command_mapping(self) -> Dict[str, Dict[str, str]]:
        """Get command mapping for different platforms"""
        return {
            # File and directory operations
            'list_files': {
                'windows_cmd': 'dir',
                'windows_ps': 'Get-ChildItem',
                'unix': 'ls'
            },
            'list_detailed': {
                'windows_cmd': 'dir',
                'windows_ps': 'Get-ChildItem -Force',
                'unix': 'ls -la'
            },
            'change_directory': {
                'windows_cmd': 'cd',
                'windows_ps': 'Set-Location',
                'unix': 'cd'
            },
            'make_directory': {
                'windows_cmd': 'mkdir',
                'windows_ps': 'New-Item -ItemType Directory',
                'unix': 'mkdir'
            },
            'remove_file': {
                'windows_cmd': 'del',
                'windows_ps': 'Remove-Item',
                'unix': 'rm'
            },
            'remove_directory': {
                'windows_cmd': 'rmdir /s',
                'windows_ps': 'Remove-Item -Recurse',
                'unix': 'rm -rf'
            },
            'copy_file': {
                'windows_cmd': 'copy',
                'windows_ps': 'Copy-Item',
                'unix': 'cp'
            },
            'copy_directory': {
                'windows_cmd': 'xcopy /e',
                'windows_ps': 'Copy-Item -Recurse',
                'unix': 'cp -r'
            },
            'move_file': {
                'windows_cmd': 'move',
                'windows_ps': 'Move-Item',
                'unix': 'mv'
            },
            
            # Text operations
            'view_file': {
                'windows_cmd': 'type',
                'windows_ps': 'Get-Content',
                'unix': 'cat'
            },
            'search_text': {
                'windows_cmd': 'findstr',
                'windows_ps': 'Select-String',
                'unix': 'grep'
            },
            'find_files': {
                'windows_cmd': 'dir /s',
                'windows_ps': 'Get-ChildItem -Recurse',
                'unix': 'find'
            },
            
            # System operations
            'show_processes': {
                'windows_cmd': 'tasklist',
                'windows_ps': 'Get-Process',
                'unix': 'ps'
            },
            'kill_process': {
                'windows_cmd': 'taskkill',
                'windows_ps': 'Stop-Process',
                'unix': 'kill'
            },
            'show_network': {
                'windows_cmd': 'netstat',
                'windows_ps': 'Get-NetTCPConnection',
                'unix': 'netstat'
            },
            'disk_usage': {
                'windows_cmd': 'dir /-c',
                'windows_ps': 'Get-WmiObject -Class Win32_LogicalDisk',
                'unix': 'df -h'
            },
            
            # Archive operations
            'create_archive': {
                'windows_cmd': 'powershell Compress-Archive',
                'windows_ps': 'Compress-Archive',
                'unix': 'tar -czf'
            },
            'extract_archive': {
                'windows_cmd': 'powershell Expand-Archive',
                'windows_ps': 'Expand-Archive',
                'unix': 'tar -xzf'
            }
        }
    
    def get_platform_key(self) -> str:
        """Get platform key for command mapping"""
        if self.is_windows:
            return 'windows_ps' if self.shell_type == 'powershell' else 'windows_cmd'
        else:
            return 'unix'
    
    def adapt_command(self, unix_command: str) -> str:
        """Adapt Unix command to current platform"""
        if not self.is_windows:
            return unix_command  # No adaptation needed for Unix-like systems
        
        # Windows command adaptation
        return self._adapt_to_windows(unix_command)
    
    def _adapt_to_windows(self, command: str) -> str:
        """Adapt Unix command to Windows"""
        command = command.strip()
        
        # Basic command substitutions
        adaptations = {
            # File operations
            r'^ls$': 'dir',
            r'^ls\s+-la?': 'dir /a',
            r'^ls\s+-l': 'dir',
            r'^ls\s+': 'dir ',
            r'^cat\s+': 'type ',
            r'^rm\s+': 'del ',
            r'^rm\s+-rf\s+': 'rmdir /s /q ',
            r'^cp\s+': 'copy ',
            r'^cp\s+-r\s+': 'xcopy /e ',
            r'^mv\s+': 'move ',
            r'^mkdir\s+': 'mkdir ',
            r'^pwd$': 'cd',
            r'^which\s+': 'where ',
            
            # Text operations
            r'^grep\s+': 'findstr ',
            r'^grep\s+-r\s+': 'findstr /s ',
            r'^find\s+\.\s+-name\s+': 'dir /s ',
            r'^find\s+\.\s+-type\s+f': 'dir /s /b',
            
            # System operations
            r'^ps\s+aux': 'tasklist',
            r'^ps$': 'tasklist',
            r'^kill\s+': 'taskkill /PID ',
            r'^kill\s+-9\s+': 'taskkill /F /PID ',
            r'^df\s+-h': 'wmic logicaldisk get caption,size,freespace',
            r'^du\s+-h': 'dir /-c',
            r'^netstat': 'netstat',
            
            # Archive operations
            r'^tar\s+-czf\s+': 'powershell Compress-Archive -Path . -DestinationPath ',
            r'^tar\s+-xzf\s+': 'powershell Expand-Archive -Path ',
        }
        
        # Apply command adaptations first
        adapted_command = command
        for pattern, replacement in adaptations.items():
            import re
            if pattern != r'/':  # Skip path separator replacement for now
                adapted_command = re.sub(pattern, replacement, adapted_command)
        
        # Apply path separator replacement more carefully
        # Only replace forward slashes that look like paths (contain dots or are at start of argument)
        import re
        # Replace paths like ./file, ../file, /path/to/file, but not command flags like /a
        path_patterns = [
            r'(\s|^)(\./[\w/.-]+)',  # ./relative/path
            r'(\s|^)(\.\.?/[\w/.-]+)',  # ../relative/path or ../path  
            r'(\s|^)(/[\w/.-]+/[\w.-]+)',  # /absolute/path/with/file
            r'(\s|^)([\w.-]+/[\w/.-]+)',  # relative/path/with/file
        ]
        
        for pattern in path_patterns:
            adapted_command = re.sub(pattern, lambda m: m.group(1) + m.group(2).replace('/', r'\\'), adapted_command)
        
        # Convert forward slashes to backslashes (do this separately to avoid regex issues)
        adapted_command = adapted_command.replace('/', '\\')
        
        return adapted_command
    
    def get_safe_execution_method(self) -> Tuple[List[str], Dict[str, any]]:
        """Get safe command execution method for current platform"""
        if self.is_windows:
            if self.shell_type == 'powershell':
                return (['powershell', '-Command'], {'shell': False})
            else:
                return (['cmd', '/c'], {'shell': False})
        else:
            return (['/bin/bash', '-c'], {'shell': False})
    
    def execute_command(self, command: str, capture_output: bool = False) -> subprocess.CompletedProcess:
        """Execute command using appropriate method for current platform"""
        adapted_command = self.adapt_command(command)
        shell_cmd, shell_kwargs = self.get_safe_execution_method()
        
        if self.is_windows:
            # For Windows, use the detected shell method
            if self.shell_type == 'powershell':
                return subprocess.run(
                    shell_cmd + [adapted_command],
                    capture_output=capture_output,
                    text=True if capture_output else False,
                    **shell_kwargs
                )
            else:
                # For CMD, use shell=True
                return subprocess.run(
                    adapted_command,
                    shell=True,
                    capture_output=capture_output,
                    text=True if capture_output else False
                )
        else:
            # For Unix-like systems, use shell command array
            return subprocess.run(
                shell_cmd + [adapted_command],
                capture_output=capture_output,
                text=True if capture_output else False,
                **shell_kwargs
            )
    
    def get_dangerous_patterns(self) -> List[str]:
        """Get dangerous command patterns for current platform"""
        patterns = {
            'windows': [
                r'format\s+[c-z]:',  # Format drives
                r'del\s+/[sq]\s+\*',  # Delete all files
                r'rmdir\s+/s\s+[c-z]:',  # Remove system directories
                r'reg\s+delete\s+HKEY',  # Registry deletion
                r'powershell.*Remove-Item.*-Recurse.*-Force',  # PowerShell dangerous deletion
                r'schtasks.*delete',  # Task scheduler manipulation
                r'net\s+user.*delete',  # User deletion
                r'wmic.*delete',  # WMI dangerous operations
            ],
            'unix': [
                r'rm\s+-rf\s+/',  # Root deletion
                r'rm\s+-rf\s+\*',  # All files deletion
                r'dd\s+if=.*of=/dev/',  # Device writing
                r'mkfs\.',  # Filesystem creation
                r'fdisk',  # Disk partitioning
                r'curl.*\|\s*sh',  # Download and execute
                r'wget.*\|\s*sh',  # Download and execute
                r'chmod\s+777\s+/',  # Dangerous permissions
                r'chown.*-R.*/',  # Recursive ownership change
            ]
        }
        
        if self.is_windows:
            return patterns['windows']
        else:
            return patterns['unix']
    
    def get_environment_variables(self) -> Dict[str, str]:
        """Get platform-specific environment variables"""
        env_vars = {}
        
        if self.is_windows:
            env_vars.update({
                'PATH_SEPARATOR': ';',
                'LINE_ENDING': '\r\n',
                'HOME_DIR': os.environ.get('USERPROFILE', ''),
                'TEMP_DIR': os.environ.get('TEMP', ''),
                'SHELL_EXECUTABLE': 'cmd.exe' if self.shell_type == 'cmd' else 'powershell.exe'
            })
        else:
            env_vars.update({
                'PATH_SEPARATOR': ':',
                'LINE_ENDING': '\n',
                'HOME_DIR': os.environ.get('HOME', ''),
                'TEMP_DIR': '/tmp',
                'SHELL_EXECUTABLE': os.environ.get('SHELL', '/bin/bash')
            })
        
        return env_vars

# Global platform instance
_platform = None

def get_platform() -> ShellPlatform:
    """Get current platform instance"""
    global _platform
    if _platform is None:
        _platform = ShellPlatform()
    return _platform

def init_platform() -> ShellPlatform:
    """Initialize platform detection"""
    global _platform
    _platform = ShellPlatform()
    return _platform
