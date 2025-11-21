import re

class PasswordChecker:

    def check_strength(self, password, is_leaked=None, leak_count=0):
        """
        Check password strength including leak status
        
        Args:
            password: Password to check
            is_leaked: Whether password was found in breaches (True/False/None)
            leak_count: Number of times found in breaches
        """
        if not password:
            return {
                'strength': 'None',
                'score': 0,
                'checks': {},
                'feedback': []
            }
        
        # Run all checks
        length_ok = len(password) >= 8
        has_upper = bool(re.search(r'[A-Z]', password))
        has_lower = bool(re.search(r'[a-z]', password))
        has_digit = bool(re.search(r'\d', password))
        has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>_\-+=\[\]\\\/;~`]', password))
        
        checks = {
            'length': length_ok,
            'uppercase': has_upper,
            'lowercase': has_lower,
            'digits': has_digit,
            'special': has_special,
            'not_leaked': is_leaked is False
        }
        
        score = 0
        if length_ok:
            score += 20
        if has_upper:
            score += 15
        if has_lower:
            score += 15
        if has_digit:
            score += 15
        if has_special:
            score += 20
        
        if is_leaked is True:

            if leak_count > 10000:
                score = min(score, 10)  

            elif leak_count > 1000:
                score = min(score, 25)  

            else:
                score = min(score, 40)  

        elif is_leaked is False:

            score += 10
        
        score = max(0, min(100, score))
        
        if score >= 80:
            strength = 'Very Strong'
        elif score >= 60:
            strength = 'Strong'
        elif score >= 40:
            strength = 'Medium'
        elif score >= 20:
            strength = 'Weak'
        else:
            strength = 'Very Weak'
        
        feedback = []
        
        if is_leaked is True:
            if leak_count > 10000:
                feedback.append(f"🚨 CRITICAL: This password was found in {leak_count:,} data breaches!")
            elif leak_count > 1000:
                feedback.append(f"⚠️ HIGH RISK: This password was found in {leak_count:,} data breaches!")
            else:
                feedback.append(f"⚠️ WARNING: This password was found in {leak_count} data breaches!")
            feedback.append("Never use a leaked password - it's extremely vulnerable!")
        
        if not length_ok:
            feedback.append("Password should be at least 8 characters long.")
        if not has_upper or not has_lower:
            feedback.append("Include both uppercase and lowercase letters.")
        if not has_digit:
            feedback.append("Add at least one number.")
        if not has_special:
            feedback.append("Include at least one special character (!@#$%^&*).")
        
        if is_leaked is False and score >= 60:
            feedback.append("✅ Good news: This password hasn't been found in any data breaches!")
        
        return {
            'strength': strength,
            'score': score,
            'checks': checks,
            'feedback': feedback,
            'is_leaked': is_leaked,
            'leak_count': leak_count
        }