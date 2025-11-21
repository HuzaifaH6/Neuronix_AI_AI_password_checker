🔐 SecureStream - Password Strength Checker
A comprehensive password security analyzer built with Python and Streamlit that helps users create strong, secure passwords and checks them against known data breaches.

✨ Features

🔍 Real-time Password Analysis - Instant strength checking
🎲 Secure Password Generator - Cryptographically secure random passwords
🤖 AI-Powered Suggestions - Smart recommendations to improve security
🚨 Data Breach Detection - Check against 10+ billion leaked passwords (HaveIBeenPwned API)
📊 Visual Strength Meter - Color-coded strength indicators
🛡️ Security Education - Learn password best practices

Check Password Strength:

Enter your password in the input field
View instant analysis with strength rating
Read AI suggestions to improve it
Check if it's been leaked in data breaches

Generate Secure Password:

Adjust length slider (8-32 characters)
Click "Generate Password"
Copy the generated password
Use it for your account

🧪 Password Checks:

✅ Minimum 8 characters
✅ Uppercase letters (A-Z)
✅ Lowercase letters (a-z)
✅ Numbers (0-9)
✅ Special characters (!@#$%^&*)
✅ No common passwords
✅ No personal information (names, years)
✅ Not found in data breaches

🌐 Data Breach Detection:
SecureStream uses the HaveIBeenPwned API to check if your password has been exposed in data breaches:

🔒 Privacy Protected - Only partial hash sent (k-anonymity)
📊 10+ Billion Passwords - Comprehensive breach database
⚡ Real-time Check - Instant results
🆓 Free API - No authentication required

How It Works:

Your password is hashed with SHA-1
Only first 5 characters of hash are sent to API
Full hash is checked locally on your device
Your actual password never leaves your computer

🛠️ Technologies Used

Python 3.8+
Streamlit - Web framework
Requests - API calls
Hashlib - Password hashing
HaveIBeenPwned API - Breach detection