import re

class AISuggestions:
    def get_suggestions(self, password, strength_data):
        suggestions = []
        strength = strength_data['strength']
        checks = strength_data['checks']
        is_leaked = strength_data.get('is_leaked', None)
        leak_count = strength_data.get('leak_count', 0)
        
        if is_leaked is True:
            if leak_count > 100000:
                suggestions.append("🚨 EMERGENCY: This password appeared in over 100K breaches! Change it NOW!")
            elif leak_count > 10000:
                suggestions.append("🚨 CRITICAL: Password found in thousands of breaches - highly compromised!")
            elif leak_count > 1000:
                suggestions.append("⚠️ DANGER: This password is known to hackers - change immediately!")
            else:
                suggestions.append("⚠️ WARNING: Password found in data breaches - do not use it!")
            
            suggestions.append("Use the password generator to create a secure, unique password or use the below one.")
            return suggestions 
        
        
        if strength in ['Very Weak', 'Weak']:
            suggestions.append("Your password is too weak and can be cracked easily")
            if not checks['special']:
                suggestions.append("Add more special characters for better security")
            if not checks['uppercase'] or not checks['lowercase']:
                suggestions.append("Try mixing uppercase and lowercase letters")
            if len(password) < 12:
                suggestions.append("Make your password longer (12+ characters)")
        
        elif strength == 'Medium':
            suggestions.append("Your password is okay but can be improved")
            if not checks['special']:
                suggestions.append("Add special characters like !@#$%")
            if len(password) < 12:
                suggestions.append("Consider making it longer")
        
        else:

            if is_leaked is False:
                suggestions.append("Excellent! Your password is strong and hasn't been leaked")
            else:
                suggestions.append("Great job! Your password is strong")
            
            suggestions.append("Remember to use a unique password for each account")
        
        if is_leaked is False:
            suggestions.append("✅ Verified: No data breaches found for this password")
        
        return suggestions
    
    
    def get_leak_severity(self, leak_count):
        """Get severity level based on leak count"""
        if leak_count == 0:
            return {'level': 'Safe', 'color': 'green', 'emoji': '✅'}
        elif leak_count < 100:
            return {'level': 'Low Risk', 'color': 'yellow', 'emoji': '⚠️'}
        elif leak_count < 1000:
            return {'level': 'Medium Risk', 'color': 'orange', 'emoji': '⚠️'}
        elif leak_count < 10000:
            return {'level': 'High Risk', 'color': 'red', 'emoji': '🔴'}
        else:
            return {'level': 'Critical', 'color': 'darkred', 'emoji': '🚨'}