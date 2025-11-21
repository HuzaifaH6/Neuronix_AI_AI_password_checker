import hashlib
import requests
from typing import Tuple

class BreachChecker:
    """Check if password has been exposed in data breaches using HaveIBeenPwned API"""
    
    def __init__(self):
        self.api_url = "https://api.pwnedpasswords.com/range/"
        
    def check_password(self, password: str) -> Tuple[bool, int]:
        """
        Check if password appears in known data breaches
        
        Args:
            password: The password to check
            
        Returns:
            Tuple of (is_breached, breach_count)
        """
        try:

            sha1_hash = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
            
            prefix = sha1_hash[:5]
            suffix = sha1_hash[5:]
            
            response = requests.get(
                f"{self.api_url}{prefix}",
                timeout=5,
                headers={'User-Agent': 'SecureStream-Password-Checker'}
            )
            
            if response.status_code != 200:
                return None, 0
            
            hashes = response.text.splitlines()
            
            for line in hashes:
                hash_suffix, count = line.split(':')
                if hash_suffix == suffix:
                    return True, int(count)
            
            return False, 0
            
        except Exception as e:
            print(f"Error checking breach status: {e}")
            return False, 0
    
    def get_breach_message(self, is_breached: bool, count: int) -> dict:
        """Generate user-friendly breach message"""
        if not is_breached:
            return {
                'status': 'safe',
                'emoji': '✅',
                'title': 'Password Not Found in Breaches',
                'message': 'This password has not been found in any known data breaches.',
                'color': '#22c55e'
            }
        
        severity = 'critical' if count > 10000 else 'high' if count > 1000 else 'medium'
        
        return {
            'status': severity,
            'emoji': '🚨' if severity == 'critical' else '⚠️',
            'title': f'Password Found in {count:,} Data Breaches!',
            'message': f'This password has been exposed {count:,} times in data breaches. Do not use it!',
            'color': '#ef4444'
        }
