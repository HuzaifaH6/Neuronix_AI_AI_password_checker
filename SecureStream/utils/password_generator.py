import secrets
import string

class PasswordGenerator:
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.special = "!@#$%^&*()_-+=[]{}|;:,.<>?"
    
    def generate(self, length=12):

        password = [
            secrets.choice(self.lowercase),
            secrets.choice(self.uppercase),
            secrets.choice(self.digits),
            secrets.choice(self.special)
        ]
        
        all_chars = self.lowercase + self.uppercase + self.digits + self.special
        for i in range(length - 4):
            password.append(secrets.choice(all_chars))
        
        secrets.SystemRandom().shuffle(password)
        
        return ''.join(password)