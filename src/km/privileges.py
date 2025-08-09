#!/usr/bin/env python3
"""
Sudo detection and privilege management for km
"""

import os
import subprocess
import re
import platform
from typing import Tuple, List, Optional
from .i18n import _

class PrivilegeManager:
    """Handle privilege requirements and sudo detection"""
    
    def __init__(self):
        self.is_windows = platform.system().lower() == 'windows'
        self.is_root = self._check_is_root()
        self.has_sudo = self._check_sudo_availability()
        self.sudo_required_patterns = self._get_sudo_patterns()
    
    def _check_is_root(self) -> bool:
        """Check if running as root/administrator (cross-platform)"""
        try:
            if self.is_windows:
                # On Windows, check if running as administrator
                import ctypes
                return ctypes.windll.shell32.IsUserAnAdmin() != 0
            else:
                # On Unix-like systems, check if uid is 0
                return os.geteuid() == 0
        except (AttributeError, ImportError, OSError):
            # Fallback: assume not root if we can't determine
            return False
    
    def _is_admin(self) -> bool:
        """Check if running as administrator on Windows"""
        if not self.is_windows:
            return False
        try:
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except:
            return False
    
    def _check_sudo_availability(self) -> bool:
        """Check if sudo is available and user has sudo privileges"""
        if self.is_root:
            return False  # Root/Admin doesn't need sudo
        
        # On Windows, sudo is not typically available
        if platform.system() == 'Windows':
            return False
        
        try:
            # Check if sudo command exists (Unix-like systems)
            result = subprocess.run(['which', 'sudo'], 
                                  capture_output=True, 
                                  text=True)
            if result.returncode != 0:
                return False
            
            # Check if user has sudo privileges (without password prompt)
            result = subprocess.run(['sudo', '-n', 'true'], 
                                  capture_output=True, 
                                  text=True)
            return result.returncode == 0
            
        except (subprocess.SubprocessError, FileNotFoundError):
            return False
    
    def _get_sudo_patterns(self) -> List[str]:
        """Get patterns that typically require sudo privileges"""
        return [
            # System package management
            r'^apt\s+(install|update|upgrade|remove)',
            r'^yum\s+(install|update|remove)',
            r'^dnf\s+(install|update|remove)',
            r'^pacman\s+-S',
            r'^brew\s+install',  # May need sudo on some systems
            
            # System file operations
            r'^cp\s+.*\s+/etc/',
            r'^mv\s+.*\s+/etc/',
            r'^rm\s+.*\s+/etc/',
            r'^mkdir\s+/etc/',
            r'^chmod\s+.*\s+/etc/',
            r'^chown\s+.*\s+/etc/',
            
            # Service management
            r'^systemctl\s+(start|stop|restart|enable|disable)',
            r'^service\s+\w+\s+(start|stop|restart)',
            
            # Network configuration
            r'^ifconfig\s+\w+\s+(up|down)',
            r'^ip\s+addr\s+add',
            r'^iptables\s+',
            
            # System configuration
            r'^mount\s+',
            r'^umount\s+',
            r'^fdisk\s+',
            r'^parted\s+',
            
            # User management
            r'^useradd\s+',
            r'^userdel\s+',
            r'^usermod\s+',
            r'^passwd\s+(?!$)',  # passwd with username (not current user)
            
            # File permissions on system directories
            r'^.*\s+/usr/',
            r'^.*\s+/opt/',
            r'^.*\s+/var/log/',
            r'^.*\s+/sys/',
            r'^.*\s+/proc/',
        ]
    
    def requires_sudo(self, command: str) -> Tuple[bool, str]:
        """Check if command requires sudo privileges"""
        if self.is_root:
            return False, _("running_as_root")
        
        if not command.strip():
            return False, _("empty_command")
        
        # Check against sudo-required patterns
        for pattern in self.sudo_required_patterns:
            if re.search(pattern, command, re.IGNORECASE):
                return True, _("requires_sudo_privileges")
        
        # Special cases that might need sudo
        if self._check_write_protected_paths(command):
            return True, _("requires_sudo_write_access")
        
        return False, _("no_sudo_required")
    
    def _check_write_protected_paths(self, command: str) -> bool:
        """Check if command tries to write to protected paths"""
        protected_paths = ['/etc/', '/usr/', '/opt/', '/var/log/', '/sys/', '/proc/']
        
        # Look for redirection to protected paths
        redirect_patterns = [
            r'>\s*(/etc/|/usr/|/opt/|/var/log/|/sys/|/proc/)',
            r'>>\s*(/etc/|/usr/|/opt/|/var/log/|/sys/|/proc/)',
        ]
        
        for pattern in redirect_patterns:
            if re.search(pattern, command):
                return True
        
        return False
    
    def get_sudo_command(self, command: str) -> str:
        """Get the sudo version of a command"""
        if self.is_root:
            return command
        
        # Don't add sudo if already present
        if command.strip().startswith('sudo '):
            return command
        
        # Always return sudo version for testing/display purposes
        # Even if sudo is not available, we show what the command should be
        return f"sudo {command}"
    
    def prompt_sudo_execution(self, command: str) -> Tuple[bool, str]:
        """Prompt user about sudo execution"""
        requires_sudo, reason = self.requires_sudo(command)
        
        if not requires_sudo:
            return False, command
        
        if not self.has_sudo:
            return False, f"{_('sudo_not_available')}: {command}"
        
        # Create informative message
        sudo_command = self.get_sudo_command(command)
        
        print_info(f"\n[!] {_('sudo_required_notice')}")
        print_info(f"[*] {_('reason')}: {reason}")
        print_info(f"[*] {_('original_command')}: {command}")
        print_info(f"[*] {_('sudo_command')}: {sudo_command}")
        print()
        
        return True, sudo_command
    
    def get_privilege_info(self) -> dict:
        """Get current privilege information"""
        info = {
            'is_root': self.is_root,
            'has_sudo': self.has_sudo,
        }
        
        # Platform-specific user info
        if not self.is_windows:
            # Unix-like systems
            info.update({
                'user_id': os.getuid(),
                'effective_user_id': os.geteuid(),
                'groups': os.getgroups() if hasattr(os, 'getgroups') else [],
            })
        else:
            # Windows systems
            info.update({
                'user_id': os.getpid(),  # Use process ID as substitute
                'effective_user_id': os.getpid(),
                'groups': [],  # Windows groups are handled differently
                'is_admin': self._is_admin(),
            })
        
        return info

# Global instance
_privilege_manager = None

def get_privilege_manager() -> PrivilegeManager:
    """Get privilege manager instance"""
    global _privilege_manager
    if _privilege_manager is None:
        _privilege_manager = PrivilegeManager()
    return _privilege_manager

def init_privilege_manager() -> PrivilegeManager:
    """Initialize privilege manager"""
    global _privilege_manager
    _privilege_manager = PrivilegeManager()
    return _privilege_manager
