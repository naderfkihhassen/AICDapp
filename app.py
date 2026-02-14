import streamlit as st
import requests
import json
import base64

# Page configuration
st.set_page_config(
    page_title="AI Community Day Mahdia - Demo",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {padding: 2rem;}
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-weight: 600;
    }
    .stButton>button:hover {background-color: #FF6B6B;}
    .info-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    h1 {color: #FF4B4B;}
    </style>
    """, unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("# 🤖 AICD Mahdia 2026")
    st.markdown("## 📍 About this Project")
    st.markdown("""
    **Built for:** AI Community Day Mahdia  
    **Date:** February 2026  
    **Location:** Mahdia, Tunisia 🇹🇳
    
    ---
    
    ### 🚀 Ultra-Simple Setup:
    
    **Option 1: Groq API (EASIEST)**
    1. Go to https://console.groq.com
    2. Sign up FREE (Google login)
    3. Go to API Keys
    4. Create new key
    5. Paste below
    
    ⚡ **Groq is FAST** - responses in <1 second!
    
    **Option 2: OpenRouter (Alternative)**
    1. Go to https://openrouter.ai
    2. Sign up FREE
    3. Get $5 free credits
    4. Get API key
    5. Paste below
    
    ---
    
    ### 🎯 Features:
    - ✨ Lightning-fast AI responses
    - 💬 Smart conversations
    - 🌍 Arabic support
    - 🎨 Clean, professional UI
    
    **Setup Time:** 5 minutes  
    **Cost:** FREE forever 🎉
    
    ---
    
    ### 📦 Installation:
    ```bash
    pip install streamlit requests
    streamlit run app.py
    ```
    
    ### 🚀 Deploy FREE:
    Push to GitHub → Deploy on Streamlit Cloud
    """)
    
    st.markdown("---")
    st.markdown("Made with ❤️ for Tunisia 🇹🇳")

# Main content
st.title("🤖 AI Community Day Mahdia - Interactive Demo")
st.markdown("### Welcome to Tunisia's AI Innovation Hub! 🇹🇳")

# API Configuration
st.markdown("---")
st.markdown("### 🔑 Choose Your FREE API")

api_choice = st.radio(
    "Select API Provider:",
    ["Groq (Recommended - Fastest)", "OpenRouter (Alternative)", "HuggingFace"],
    help="Groq is fastest and easiest to set up!"
)

if "Groq" in api_choice:
    st.info("🚀 Get your FREE Groq API key at https://console.groq.com/keys")
    api_key = st.text_input("Groq API Key:", type="password")
    api_endpoint = "groq"
elif "OpenRouter" in api_choice:
    st.info("🌐 Get FREE credits at https://openrouter.ai/keys")
    api_key = st.text_input("OpenRouter API Key:", type="password")
    api_endpoint = "openrouter"
else:
    st.info("🤗 Get your FREE HuggingFace token at https://huggingface.co/settings/tokens")
    api_key = st.text_input("HuggingFace Token:", type="password")
    api_endpoint = "huggingface"

if api_key:
    st.success(f"✅ {api_choice.split()[0]} configured!")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me anything... (Try: 'Tell me about AI in Tunisia' or write in Arabic!)"):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate AI response
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                try:
                    if api_endpoint == "groq":
                        # Groq API (FAST!)
                        url = "https://api.groq.com/openai/v1/chat/completions"
                        headers = {
                            "Authorization": f"Bearer {api_key}",
                            "Content-Type": "application/json"
                        }
                        data = {
                            "model": "llama-3.3-70b-versatile",
                            "messages": [{"role": m["role"], "content": m["content"]} 
                                       for m in st.session_state.messages],
                            "temperature": 0.7,
                            "max_tokens": 1024
                        }
                        
                        response = requests.post(url, headers=headers, json=data, timeout=30)
                        
                        if response.status_code == 200:
                            result = response.json()
                            ai_response = result['choices'][0]['message']['content']
                            st.markdown(ai_response)
                            st.session_state.messages.append({"role": "assistant", "content": ai_response})
                        else:
                            st.error(f"Error {response.status_code}: {response.text}")
                            st.info("💡 Make sure your API key is correct!")
                    
                    elif api_endpoint == "openrouter":
                        # OpenRouter API
                        url = "https://openrouter.ai/api/v1/chat/completions"
                        headers = {
                            "Authorization": f"Bearer {api_key}",
                            "Content-Type": "application/json"
                        }
                        data = {
                            "model": "meta-llama/llama-3.2-3b-instruct:free",
                            "messages": [{"role": m["role"], "content": m["content"]} 
                                       for m in st.session_state.messages]
                        }
                        
                        response = requests.post(url, headers=headers, json=data, timeout=30)
                        
                        if response.status_code == 200:
                            result = response.json()
                            ai_response = result['choices'][0]['message']['content']
                            st.markdown(ai_response)
                            st.session_state.messages.append({"role": "assistant", "content": ai_response})
                        else:
                            st.error(f"Error {response.status_code}: {response.text}")
                    
                    else:
                        # HuggingFace (if user insists)
                        st.warning("⚠️ HuggingFace API can be slow. Try Groq for better experience!")
                        url = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.3"
                        headers = {"Authorization": f"Bearer {api_key}"}
                        data = {"inputs": prompt}
                        
                        response = requests.post(url, headers=headers, json=data, timeout=30)
                        
                        if response.status_code == 200:
                            result = response.json()
                            ai_response = result[0]['generated_text']
                            st.markdown(ai_response)
                            st.session_state.messages.append({"role": "assistant", "content": ai_response})
                        else:
                            st.error(f"Error: {response.text}")
                            st.info("💡 Try switching to Groq API for better reliability!")
                
                except Exception as e:
                    st.error(f"Connection error: {str(e)}")
                    st.info("💡 Check your internet connection and API key")
    
    # Clear chat button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🔄 Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    
    # Examples
    st.markdown("---")
    st.markdown("### 💡 Try These Examples:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **🇹🇳 About Tunisia**
        - "What are AI opportunities in Tunisia?"
        - "Future of tech in North Africa"
        """)
    
    with col2:
        st.markdown("""
        **🤖 AI Questions**
        - "Explain machine learning simply"
        - "How to start learning AI?"
        """)
    
    with col3:
        st.markdown("""
        **🌍 Arabic Support**
        - "اكتب عن الذكاء الاصطناعي"
        - "ما هو مستقبل التكنولوجيا؟"
        """)

else:
    # No API key yet
    st.markdown("---")
    st.info("👆 Choose an API provider and enter your key to start chatting!")
    
    st.markdown("## 🌟 Why This Demo?")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        ### ⚡ Lightning Fast
        - Groq: <1 second responses
        - No waiting around
        - Real-time feel
        """)
    
    with col2:
        st.markdown("""
        ### 🆓 100% Free
        - No credit card
        - Free forever
        - Multiple options
        """)
    
    with col3:
        st.markdown("""
        ### 🇹🇳 Tunisia Ready
        - Arabic support
        - Easy to customize
        - Open source
        """)
    
    st.markdown("---")
    st.markdown("## ⚡ Quick Start (5 Minutes)")
    
    st.code("""
# 1. Install (30 seconds)
pip install streamlit requests

# 2. Get FREE API key (2 minutes)
# Go to: https://console.groq.com/keys
# Sign up → Create key → Copy it

# 3. Run! (instantly)
streamlit run app.py

# 4. Paste your API key and chat!
    """, language="bash")
    
    st.markdown("---")
    st.success("🎯 **PRO TIP:** Groq is THE FASTEST free AI API. Perfect for demos!")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p><strong>AI Community Day Mahdia 2026</strong></p>
    <p>Building Tunisia's AI Future Together 🇹🇳</p>
</div>
""", unsafe_allow_html=True)