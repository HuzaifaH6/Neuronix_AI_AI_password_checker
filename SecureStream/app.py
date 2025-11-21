import streamlit as st
from utils.password_checker import PasswordChecker
from utils.password_generator import PasswordGenerator
from utils.ai_suggestions import AISuggestions
from utils.leak_checker import BreachChecker

st.set_page_config( 
    page_title="Password Strength Checker",
    page_icon="🔐",
    layout="wide"
)

if 'checker' not in st.session_state:
    st.session_state.checker = PasswordChecker()
if 'generator' not in st.session_state:
    st.session_state.generator = PasswordGenerator()
if 'ai' not in st.session_state:
    st.session_state.ai = AISuggestions()
if 'breach_checker' not in st.session_state:
    st.session_state.breach_checker = BreachChecker()
if 'show_password' not in st.session_state:
    st.session_state.show_password = False
if 'generated_password' not in st.session_state:
    st.session_state.generated_password = ""
if 'password_input' not in st.session_state:
    st.session_state.password_input = ""

checker = st.session_state.checker
generator = st.session_state.generator
ai = st.session_state.ai
breach_checker = st.session_state.breach_checker

with st.sidebar:
    st.title("🔑 Generate a Strong Password")
    
    st.write("Select password length:")
    length = st.slider("Password Length", min_value=8, max_value=32, value=12 , label_visibility="collapsed")
    st.write(f"Length: {length}")
    
    
    if st.button("Generate Password", use_container_width=True):
        st.session_state.generated_password = generator.generate(length)
    
    if st.session_state.generated_password:
        st.write("**Suggested Password:**")
        st.code(st.session_state.generated_password)
        
        if st.button("Use this password", use_container_width=True):
            st.session_state.password_input = st.session_state.generated_password

st.title("🔐 Password Strength Checker")
st.write("---")

st.session_state.password_input = st.text_input(
        "Enter your password:",
        type="default" if st.session_state.show_password else "password",
        placeholder="Type your password here...",
        value=st.session_state.password_input
    )

if st.session_state.password_input:

    with st.spinner("Checking breach database..."):
        is_leaked, leak_count = breach_checker.check_password(st.session_state.password_input)
        breach_info = breach_checker.get_breach_message(is_leaked, leak_count)
    
    result = checker.check_strength(st.session_state.password_input, is_leaked, leak_count)
    strength = result['strength']
    score = result['score']
    checks = result['checks']
    feedback = result['feedback']
    
    st.write("---")
    
    if is_leaked is True:

        st.title(f"Password Complexity: WEAK")
        st.error("🚨 CRITICAL: This password has been leaked in data breaches!")
    else:

        if strength == 'Very Weak':
            st.title(f"Password Complexity: 🔴 {strength}")
            st.error("🔴 Weak Password - Make it stronger!")
        elif strength == 'Weak':
            st.title(f"Password Complexity: 🟠 {strength}")
            st.warning("🟠 Weak Password - Make it stronger!")
        elif strength == 'Medium':
            st.title(f"Password Complexity: 🟡 {strength}")
            st.info("🟡 Medium Password - Good, but can be improved!")
        elif strength == 'Strong':
            st.title(f"Password Complexity: 🟢 {strength}")
            st.success("🟢 Strong Password - Could be improved slightly.")
        else:
            st.title(f"Password Complexity: 🟢 {strength}")
            st.success("🟢 Excellent Password!")
    
    st.write("---")
    st.write("### 🔍 Password Check")
    
    if breach_info['status'] == 'safe':
        st.success(f"{breach_info['emoji']} **{breach_info['title']}**")
        st.info(breach_info['message'])
    elif breach_info['status'] == 'error':
        st.warning(f"{breach_info['emoji']} **{breach_info['title']}**")
        st.write(breach_info['message'])
    elif breach_info['status'] in ['medium', 'high', 'critical']:
          st.error(f"{breach_info['emoji']} **{breach_info['title']}**")

    st.write("---")
    st.write("### Requirements:")
    
    if checks['length']:
        st.write("✅ Password should be at least 8 characters long.")
    else:
        st.write("❌ Password should be at least 8 characters long.")
    
    if checks['uppercase'] and checks['lowercase']:
        st.write("✅ Include both uppercase and lowercase letters.")
    else:
        st.write("❌ Include both uppercase and lowercase letters.")
    
    if checks['special']:
        st.write("✅ Include at least one special character (!@#$%^&*).")
    else:
        st.write("❌ Include at least one special character (!@#$%^&*).")
    
    if checks.get('not_leaked'):
        st.write("✅ Not found in any data breaches.")
    elif is_leaked is True:
        st.write("❌ Found in data breaches - CHANGE IMMEDIATELY!")
    
    
    
    st.write("### Strength Progress:")
    
    if is_leaked is True:
        st.error("Score severely reduced due to password leak!")
    
    st.progress(score / 100)

    
    if is_leaked is True:
        st.warning(f"⚠️ Original score was reduced because this password was found {leak_count:,} times in data breaches.")
    
    st.write("---")
    
    st.write("### 🤖 AI Suggestions:")
    suggestions = ai.get_suggestions(st.session_state.password_input, result)
    for suggestion in suggestions:
        st.write(f"• {suggestion}")
    
    if strength in ['Very Weak', 'Weak', 'Medium'] or is_leaked is True:
        suggested = generator.generate(12)
        st.write("---")
        st.write(f"### 💡 Try this strong password:\t{suggested}")
        
        st.code(suggested)
        
        if st.button("Use this password", key="use_suggested_password", use_container_width=True):
            st.session_state.password_input = suggested
            st.rerun()
            
        if is_leaked is True:
            st.error("⚠️ Please replace your leaked password immediately!")
            
else:
        st.info("👆 Enter a password above to check its strength")