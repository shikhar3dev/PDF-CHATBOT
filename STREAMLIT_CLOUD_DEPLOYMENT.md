# 🚀 PDF Chatbot - Streamlit Cloud Deployment Guide

## Quick Deployment to Streamlit Cloud (Recommended)

Streamlit Cloud is the easiest way to deploy this app. Follow these steps:

### Step 1: Prepare Your GitHub Repository

The repository is ready at: `https://github.com/your-username/pdf-chatbot`

Ensure all files are committed (already done):
- ✅ app.py (main application)
- ✅ requirements.txt (updated with pure-Python dependencies)
- ✅ .env.example (API key template)
- ✅ .gitignore (protects .env from being committed)
- ✅ README.md (project documentation)

### Step 2: Set Up Streamlit Cloud Account

1. Go to **https://streamlit.io/cloud**
2. Click **"Sign up"** or **"Sign in"**
3. Choose **"Sign in with GitHub"** (easiest option)
4. Authorize Streamlit to access your GitHub repositories

### Step 3: Deploy Your App

1. In Streamlit Cloud dashboard, click **"New app"**
2. Select:
   - **Repository**: `your-username/pdf-chatbot`
   - **Branch**: `main` (or `master`)
   - **Main file path**: `app.py`
3. Click **"Deploy!"**

Streamlit Cloud will:
- Clone your repository
- Install dependencies from requirements.txt
- Start the app on a public URL

Your app will be live at: `https://your-app-name-xxxxx.streamlit.app`

### Step 4: Configure Secrets (API Keys)

Streamlit Cloud provides a secure way to manage secrets:

1. In your Streamlit Cloud app settings, click **"Manage secrets"**
2. Add your API keys in the format:
```
GEMINI_API_KEY = "your_gemini_api_key_here"
OPENAI_API_KEY = "your_openai_api_key_here"
```

**Important**: Never commit .env file with real keys to GitHub!

---

## Alternative Deployment Options

### Render.com
Use the included `render.yaml`:
1. Go to **https://render.com**
2. Click **"New +" → "Web Service"**
3. Choose **"Build and deploy from a Git repository"**
4. Select your repository
5. Render will auto-detect render.yaml and deploy

### Railway.app
Use the included `railway.json`:
1. Go to **https://railway.app**
2. Click **"Start a New Project"**
3. Select **"Deploy from GitHub repo"**
4. Railway will read railway.json and deploy

### Docker Deployment (Self-hosted)
```bash
# Build Docker image
docker build -t pdf-chatbot .

# Run container
docker run -p 8501:8501 \
  -e GEMINI_API_KEY=your_key \
  pdf-chatbot
```

---

## Environment Variables Required

| Variable | Required | Source |
|----------|----------|--------|
| `GEMINI_API_KEY` | Optional | [Google AI Studio](https://aistudio.google.com/app/apikeys) |
| `OPENAI_API_KEY` | Optional | [OpenAI Platform](https://platform.openai.com/api-keys) |

**Note**: App works with either API key. If both provided, Gemini is used first.

---

## Troubleshooting

### App shows "connection refused" after upload?
- This is now **FIXED** in the latest version
- All native dependencies (PyPDFLoader, SentenceTransformer, FAISS) have been replaced with pure-Python alternatives
- Dependencies: PyPDF2, pure-Python embeddings, pure-Python cosine similarity search

### How do I add more API keys later?
In Streamlit Cloud settings → Manage secrets → Add new key

### Can I use my own domain?
Yes! Streamlit Cloud supports custom domains (paid tier).

---

## After Deployment

Your app is live! You can:
- Share the link: https://your-app-name-xxxxx.streamlit.app
- Upload PDFs and ask questions about them
- Use summarization features
- Get source citations for every answer

---

## Support

For deployment issues:
- **Streamlit Cloud Docs**: https://docs.streamlit.io/deploy/streamlit-cloud
- **GitHub Issues**: Report bugs in your repository

Happy deploying! 🎉
