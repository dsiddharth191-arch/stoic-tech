import streamlit as st

# 1. Essential Bot Content (Top of Script)
st.set_page_config(page_title="Stoic Technologies", layout="centered")
st.title("🛡️ Stoic Technologies")
st.write("Quantitative Trading Infrastructure & Execution Bridge.")
st.write("Contact: support@stoictechnologies.in")

# 2. Sidebar Navigation for Compliance Pages
page = st.sidebar.radio("Navigation", ["Home", "Terms", "Privacy", "Refunds", "Contact"])

if page == "Home":
    st.header("Automated Strategy execution")
    st.write("Standardized execution tools for Indian Equity Markets.")
    st.button("Subscribe for ₹2,000")

elif page == "Terms":
    st.header("Terms & Conditions")
    st.write("1. Stoic Technologies is a software provider, not a SEBI Registered Advisor.")
    st.write("2. No profit guarantees are provided. Trading involves market risk.")

elif page == "Privacy":
    st.header("Privacy Policy")
    st.write("Your broker API keys are encrypted and stored securely.")

elif page == "Refunds":
    st.header("Refund Policy")
    st.write("Subscriptions are non-refundable once the trading month has started.")

elif page == "Contact":
    st.header("Contact Details")
    st.write("Email: support@stoictechnologies.in")
    st.write("Location: Bengaluru, India")
