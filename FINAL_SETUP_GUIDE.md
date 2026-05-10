# 🚀 PDF Chatbot - Complete Setup & Deployment Guide

## Your GitHub Username
**GitHub**: `shikhar3dev`

---

## Phase 1: Complete GitHub Setup (5 minutes)

### Step 1: Create Repository on GitHub
1. Go to **https://github.com/new**
2. Fill in these details:
   - **Repository name**: `pdf-chatbot`
   - **Description**: PDF Chatbot with pure-Python dependencies (Streamlit, PyPDF2)
   - **Visibility**: Public ✓
   - **Initialize with**: Leave unchecked (we already have code)
3. Click **"Create repository"**

### Step 2: Push Your Code (Run in Terminal)

Your code is already committed locally (58 files). Now push it:

```powershell
cd "c:\PDF Chatbot"
git remote add origin https://github.com/shikhar3dev/pdf-chatbot.git
git branch -M main
git push -u origin main
```

This will upload all your files to: **https://github.com/shikhar3dev/pdf-chatbot**

---

## Phase 2: Deploy to Streamlit Cloud (2 minutes)

### Step 1: Go to Streamlit Cloud
- Visit **https://streamlit.io/cloud**
- Click **"Sign in"** → **"Sign in with GitHub"**
- Authorize Streamlit to access your GitHub repos

### Step 2: Deploy Your App
1. Click **"New app"**
2. Select:
   - **Repository**: `shikhar3dev/pdf-chatbot`
   - **Branch**: `main`
   - **Main file path**: `app.py`
3. Click **"Deploy!"**

Streamlit Cloud will automatically:
- Clone your repository
- Install dependencies from `requirements.txt`
- Start your app on a public URL

### Step 3: Add Your API Keys
1. In Streamlit Cloud app settings, click **"Manage secrets"**
2. Add your API keys:
   ```
   GEMINI_API_KEY = "your_gemini_key_here"
   OPENAI_API_KEY = "your_openai_key_here"
   ```
3. Redeploy

**Your app will be live at**: `https://pdf-chatbot-shikhar3dev.streamlit.app` (or similar)

---

## ✅ What's Included in Your Repository

### Core Files
- **app.py** - Complete Streamlit PDF chatbot (600+ lines)
- **requirements.txt** - Minimal dependencies (Streamlit, PyPDF2, OpenAI, Google Generative AI)
- **README.md** - Project documentation
- **.env.example** - API key template
- **.gitignore** - Protects .env from being committed

### Config Files
- **.streamlit/config.toml** - Streamlit theme and settings
- **render.yaml** - Render.com deployment config
- **railway.json** - Railway.app deployment config
- **Dockerfile** - Docker container config
- **Procfile** - Heroku deployment config

### Documentation
- **STREAMLIT_CLOUD_DEPLOYMENT.md** - Detailed Streamlit Cloud guide
- **DEPLOYMENT.md** - Alternative deployment options

---

## 🎯 Technology Stack

| Component | Technology |
|-----------|-----------|
| Frontend | Streamlit 1.28+ |
| PDF Reading | PyPDF2 (pure Python) |
| Embeddings | MD5-hash based (pure Python) |
| Vector Search | Cosine similarity (pure Python) |
| LLM | Google Gemini or OpenAI |
| Deployment | Streamlit Cloud (recommended) |

---

## 🔑 API Key Setup

### Option 1: Google Gemini (Recommended)
1. Go to **https://aistudio.google.com/app/apikeys**
2. Create new API key
3. Add to `.env`: `GEMINI_API_KEY=your_key_here`

### Option 2: OpenAI
1. Go to **https://platform.openai.com/api-keys**
2. Create new secret key
3. Add to `.env`: `OPENAI_API_KEY=sk_your_key_here`

**The app works with either or both!**

---

## 📋 Manual GitHub Commands Reference

If you're running commands directly:

```powershell
# Navigate to project
cd "c:\PDF Chatbot"

# Check git status
git status

# View commits
git log --oneline -5

# Push to GitHub (after creating repo)
git remote add origin https://github.com/shikhar3dev/pdf-chatbot.git
git branch -M main
git push -u origin main

# Pull latest changes (after making edits on GitHub)
git pull origin main
```

---

## 🐳 Alternative: Docker Deployment

If you prefer Docker:

```bash
# Build image
docker build -t pdf-chatbot .

# Run locally with environment variables
docker run -p 8501:8501 \
  -e GEMINI_API_KEY=your_key \
  -e OPENAI_API_KEY=your_key \
  pdf-chatbot
```

---

## 🚨 Troubleshooting

### "Repository not found" when pushing
- Make sure you created the repository on GitHub first at github.com/new
- Replace `shikhar3dev` with your actual GitHub username

### App shows "connection timeout" after upload?
- This is fixed! Pure-Python implementation doesn't have native library crashes
- Check Streamlit Cloud logs if issues persist

### API keys not working?
- Verify keys are correct in Streamlit Cloud secrets (not in code)
- Make sure you copied the ENTIRE key without extra spaces
- Try the other API provider (Gemini or OpenAI)

---

## ✨ What You Get

✅ **Fully working PDF chatbot** ready for production  
✅ **No native dependencies** - pure Python (Windows-friendly)  
✅ **Multiple deployment options** - Streamlit Cloud, Render, Railway, Docker  
✅ **API flexibility** - Works with Gemini or OpenAI  
✅ **Session persistence** - Chat history maintained during session  
✅ **Source attribution** - See which PDF chunks answers come from  

---

## 🎉 Next Steps

1. **Create GitHub repo** - https://github.com/new
2. **Push code** - Run commands above
3. **Deploy to Streamlit Cloud** - https://streamlit.io/cloud
4. **Share link** - Your app is now live!

---

**Questions?** Check the detailed guides in your repository!
