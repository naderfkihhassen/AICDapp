# 🤖 AI Community Day Mahdia - Streamlit Demo

Built for AI Community Day Mahdia 2026 🇹🇳

## ⚡ 30-Minute Setup Guide

### Step 1: Install Dependencies (1 minute)
```bash
pip install streamlit requests
```

### Step 2: Get FREE HuggingFace API Key (5 minutes)

1. Go to https://huggingface.co/
2. Click "Sign Up" (use Google/GitHub for fastest signup)
3. Once logged in, go to https://huggingface.co/settings/tokens
4. Click "New token"
5. Give it a name (e.g., "AICD Mahdia Demo")
6. Select "Read" permissions
7. Click "Generate token"
8. **Copy the token** - you'll paste it in the app!

### Step 3: Run Locally (1 minute)
```bash
streamlit run app.py
```

Your app will open at `http://localhost:8501`

### Step 4: Deploy for FREE (10-15 minutes)

#### Option A: Streamlit Cloud (Recommended - Easiest)

1. **Create GitHub account** (if you don't have one)
   - Go to https://github.com/signup

2. **Create new repository**
   - Click "+" → "New repository"
   - Name it: `aicd-mahdia-demo`
   - Make it Public
   - Click "Create repository"

3. **Upload files**
   - Click "uploading an existing file"
   - Drag & drop: `app.py` and `requirements.txt`
   - Click "Commit changes"

4. **Deploy on Streamlit Cloud**
   - Go to https://streamlit.io/cloud
   - Click "Sign in with GitHub"
   - Click "New app"
   - Select your repository: `aicd-mahdia-demo`
   - Main file path: `app.py`
   - Click "Deploy!"

5. **Wait 2-3 minutes** - your app will be live!

#### Option B: Railway (Alternative - Also Free)

1. Go to https://railway.app/
2. Sign in with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repository
5. Railway auto-detects Streamlit
6. Click "Deploy"

## 🎯 Features

- **AI Text Generation**: Create content using Mistral-7B
- **AI Chat Assistant**: Interactive conversation with AI
- **Image Analysis**: Upload images for AI descriptions
- **Arabic Support**: Works with Arabic text
- **Clean UI**: Professional, event-ready interface

## 📱 How to Use

1. Open the app
2. Enter your HuggingFace API key in the sidebar
3. Choose a feature:
   - **Text Generator**: Create AI-written content
   - **Chat Assistant**: Ask questions and chat
   - **Image Analysis**: Upload and analyze images

## 🛠️ Tech Stack

- **Frontend**: Streamlit (Python)
- **AI Models**: HuggingFace Inference API
  - Mistral-7B-Instruct (Text & Chat)
  - BLIP (Image Captioning)
- **Hosting**: Streamlit Cloud (Free tier)
- **Cost**: $0.00 - 100% FREE!

## 🚀 Why This Stack?

✅ **No backend needed** - Streamlit handles everything  
✅ **No credit card** - HuggingFace is free  
✅ **No deployment costs** - Streamlit Cloud free tier  
✅ **Professional UI** - Clean, modern design  
✅ **Production ready** - Can handle real users  
✅ **Easy to extend** - Add more features easily  

## 🇹🇳 Perfect for Tunisia

- Supports Arabic language
- Runs on free infrastructure
- Easy to customize
- Great for demos and education
- Community-friendly

## 📝 Customization Ideas

1. **Add more models**:
   - Translation (English ↔ Arabic)
   - Sentiment analysis
   - Text summarization

2. **Connect to databases**:
   - Save user interactions
   - Track usage statistics

3. **Add authentication**:
   - User login system
   - Personal API key storage

4. **Tunisian themes**:
   - Tunisia flag colors
   - Arabic UI elements
   - Local language examples

## 🆘 Troubleshooting

**API Error 503**: Model is loading, wait 20 seconds and try again  
**API Error 401**: Check your API key is correct  
**App won't start**: Make sure you installed dependencies  

## 📞 Support

Built for AI Community Day Mahdia 2026  
Questions? Ask during the event! 🎉

## 📄 License

MIT License - Free to use, modify, and share!

---

**Made with ❤️ for the Tunisian AI Community**
