# 🔐 SecureStream - Password Strength Checker
A Python-based password security analyzer that checks password strength and detects data breaches in real-time.

## ✨ Features

- 🔍 Real-time Strength Analysis - Instant password security assessment
- 🚨 Breach Detection - Check against 10+ billion leaked passwords
- 🎲 Password Generator - Create cryptographically secure passwords
- 🤖 AI Suggestions - Smart recommendations to improve security
- 🛡️ Privacy First - Passwords never stored or transmitted

## 🎯 What It Checks
- ✅ Password length (8+ characters)
- ✅ Uppercase & lowercase letters
- ✅ Numbers & special characters
- ✅ Data breach exposure (HaveIBeenPwned API)

## 🔒 How It Works

- Enter your password
- Get instant strength rating (Weak → Strong)
- View AI-powered improvement suggestions
- Check if password was leaked in data breaches
- Generate secure passwords if needed

### Privacy: Uses k-anonymity - only partial password hash sent to API, actual password never leaves your device.


## 🛠️ Technologies

#### 1) Python - Backend logic
#### 2) Streamlit - Web interface
#### 3) HaveIBeenPwned API - Breach database
#### 4) SHA-1 Hashing - Secure password checking
