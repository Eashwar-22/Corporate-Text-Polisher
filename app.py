import streamlit as st
from src.inference import EmailPolisher
import os

# Page Config
st.set_page_config(
    page_title="Passive-Aggressive Email Polisher",
    page_icon="📧",
    layout="centered"
)

# Styling
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .stTextArea textarea {
        font-size: 16px;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f0fff4;
        border: 1px solid #c6f6d5;
        color: #2f855a;
        font-size: 18px;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("Passive-Aggressive Email Polisher")
st.markdown("Transform your frustration into corporate diplomacy.")

# Initialize Model (Cached)
@st.cache_resource
def get_polisher():
    # Prioritize the quantized model if it exists
    if os.path.exists("models/quantized_t5.pth"):
        model_path = "models/quantized_t5.pth"
    else:
        model_path = "models/final_model"
        
    return EmailPolisher(model_path=model_path)

try:
    polisher = get_polisher()
    model_loaded = True
except Exception as e:
    st.error(f"Error loading model: {e}")
    model_loaded = False

# Input
input_text = st.text_area("Hold nothing back:", height=150, placeholder="e.g., This code is garbage and you should feel bad.")

if st.button("Polish My Email", type="primary"):
    if input_text:
        with st.spinner("Translating anger to professionalism..."):
            try:
                # If model files exist, use them. Otherwise, warn the user.
                if not os.path.exists("models/final_model") and not os.path.exists("models/quantized_t5.pth"):
                    st.warning("⚠️ Custom model not found. Using base model/mock logic. Result may not be accurate.")
                
                result = polisher.polish(input_text)
                
                st.subheader("Professional Version:")
                st.markdown(f'<div class="success-box">{result}</div>', unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.info("Please enter some text to polish.")

