import streamlit as st
import random
import string

def generate_secure_password(length, use_upper, use_lower, use_digits, use_symbols):
    char_pool = ""
    if use_upper:
        char_pool += string.ascii_uppercase
    if use_lower:
        char_pool += string.ascii_lowercase
    if use_digits:
        char_pool += string.digits
    if use_symbols:
        char_pool += string.punctuation
        
    if not char_pool:
        return None
        
    return "".join(random.choice(char_pool) for _ in range(length))

# UI Document Configuration Layout
st.title("🚀 DecodeLabs Security Phase")
st.subheader("Project 3: Random Password Generator (Security Core)")
st.caption("Status: Operational | Native Core Library Modules Loaded")
st.divider()

st.markdown("### 🛠️ Policy Control Matrix")

# Side parameters mapping to follow security standard constraints
length = st.slider("Select Target Character Absolute Length:", min_value=6, max_value=64, value=14)

# NIST Metrics Info Banner Callout Block
if length < 12:
    st.warning("⚠️ Modern Framework Alert: NIST guidelines recommend minimum sizes of 12-15+ items to mitigate attack risks.")
else:
    st.success("🔒 Structural length metrics adhere to standard high-entropy profiles.")

# Toggles for customizing pool generation array states
col1, col2 = st.columns(2)
with col1:
    inc_upper = st.checkbox("Include Uppercase Letters (A-Z)", value=True)
    inc_lower = st.checkbox("Include Lowercase Letters (a-z)", value=True)
with col2:
    inc_digits = st.checkbox("Include Numerical Digits (0-9)", value=True)
    inc_symbols = st.checkbox("Include Core Symbols (!@#$)", value=False)

st.divider()
st.markdown("### 🔑 Transformation Pipeline Production")

if st.button("Initialize Random Selection Sequence"):
    # Structural Error validation checks
    generated_credential = generate_secure_password(length, inc_upper, inc_lower, inc_digits, inc_symbols)
    
    if generated_credential is None:
        st.error("💥 System Assembly Collision: You must toggle on at least one character matrix field dataset pool.")
    else:
        st.success("State generation pass successfully calculated!")
        # Renders the final output item string in a copyable code component interface block
        st.code(generated_credential, language="text")
        
        # Micro-Entropy Data Calculation
        possible_base = 0
        if inc_upper: possible_base += 26
        if inc_lower: possible_base += 26
        if inc_digits: possible_base += 10
        if inc_symbols: possible_base += len(string.punctuation)
        
        st.info(f"**Structural Context Matrix Metrics:** Searching keyspace size pool = {possible_base} unique variations per slot index over power bounds of length **{length}**.")