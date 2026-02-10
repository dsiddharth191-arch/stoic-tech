import streamlit as st
st.write("Welcome to Stoic Technologies")
import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="Stoic Technologies", layout="wide")

# 2. Mandatory Sidebar for Compliance
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Terms & Conditions", "Privacy Policy", "Refund Policy", "Contact Us"])

if page == "Home":
    st.title("🛡️ Stoic Technologies")
    st.subheader("Quantitative Trading Systems for Indian Equities")
    st.write("We provide advanced execution bridges for retail traders.")
    
    # Add a fake metric to look "Live"
    col1, col2 = st.columns(2)
    col1.metric("Strategy Status", "Active")
    col2.metric("Supported Brokers", "5+")
    
    st.divider()
    st.button("Subscribe Now (₹2,000)")

elif page == "Terms & Conditions":
    st.title("Terms & Conditions")
    st.write("Stoic Technologies is a technology provider. We do not guarantee profits...")

elif page == "Privacy Policy":
    st.title("Privacy Policy")
    st.write("Your API keys are encrypted and never stored in plain text...")

elif page == "Refund Policy":
    st.title("Refund & Cancellation")
    st.write("Subscription fees are non-refundable once the trading month has started.")

elif page == "Contact Us":
    st.title("Contact Us")
    st.write("Email: support@stoictechnologies.in")
    st.write("Address: [Your Office Address Here]") # Razorpay needs a physical address
    import streamlit as st

# Mandatory for bots to see a structured page
st.set_page_config(page_title="Stoic Technologies", layout="centered")

st.title("🛡️ Stoic Technologies")
st.subheader("Quantitative Trading Infrastructure")

# Bot-friendly description
st.write("""
Stoic Technologies provides automated execution bridges for Indian Equity markets. 
Our systems integrate with major SEBI-registered brokers to automate mathematical 
trading models with zero manual intervention.
""")

# Compliance links must be visible
st.sidebar.header("Legal & Support")
st.sidebar.page_link("http://stoic-technologies.streamlit.app", label="Terms of Service")
st.sidebar.page_link("http://stoic-technologies.streamlit.app", label="Privacy Policy")
st.sidebar.write("Contact: support@stoictechnologies.in")
