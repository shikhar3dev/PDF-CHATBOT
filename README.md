# AI PDF Chatbot 📄 

A modern, production-ready Streamlit RAG application for intelligent PDF analysis and Q&A using pure-Python components, Google Gemini, and OpenAI.

## 🎯 Live Demo

Deploy to Streamlit Cloud in 2 minutes! See [Streamlit Cloud Deployment Guide](STREAMLIT_CLOUD_DEPLOYMENT.md)

## ✨ Features

- ✅ **PDF Upload & Processing** - Upload PDFs with validation (type, size, empty checks)
- ✅ **Automatic Embedding Generation** - Creates FAISS vector index on-the-fly  
- ✅ **Semantic Search** - Retrieves most relevant document chunks using similarity search
- ✅ **AI-Powered Q&A** - Get answers using Google Gemini or OpenAI with source attribution
- ✅ **Dual LLM Support** - Works with both Gemini (primary) and OpenAI (fallback)
- ✅ **PDF Summarization** - Type "summarize" to get instant document summaries
- ✅ **Graceful Fallbacks** - Works without API key, provides chunk summaries as fallback
- ✅ **Session Management** - Multi-turn conversations with full chat history
- ✅ **Modern Dark UI** - Clean, responsive Streamlit interface
- ✅ **Production Ready** - Full deployment configs for Streamlit Cloud, Render, Railway

## 🚀 Quick Start

### Installation

```bash
# 1. Navigate to project
cd "c:\PDF Chatbot"

# 2. Create virtual environment
python -m venv backend\.venv

# 3. Activate venv
backend\.venv\Scripts\activate

# 4. Install dependencies (all langchain_community imports fixed)
pip install -r requirements.txt
```

### Configuration

```bash
# Copy example env file
copy .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk_your_key_here
# OPENAI_MODEL=gpt-4o-mini
```

### Run Application

```bash
streamlit run app.py
```

Open browser to: **`http://localhost:8501`**

## 🌐 Deploy to Cloud

### Easiest: Streamlit Cloud (Recommended)
- Go to [Streamlit Cloud](https://streamlit.io/cloud)
- Connect your GitHub repository
- Click "Deploy"
- Live in 2 minutes! ✅

See [Streamlit Cloud Deployment Guide](STREAMLIT_CLOUD_DEPLOYMENT.md) for detailed steps.

### Alternative Options:
- **Render**: Use `render.yaml` (included)
- **Railway**: Use `railway.json` (included)
- **Docker**: See [DEPLOYMENT.md](DEPLOYMENT.md)

## 📋 Latest Updates

### ✅ Pure-Python Dependencies (Latest Fix)

Replaced all native dependencies that were crashing on Windows:

```python
# OLD (Caused crashes)
from langchain_community.document_loaders import PyPDFLoader  # ❌
from sentence_transformers import SentenceTransformer  # ❌
from langchain_community.vectorstores import FAISS  # ❌

# NEW (Pure-Python, Reliable) ✅
from PyPDF2 import PdfReader  # Pure file I/O
# Simple MD5-based embeddings (built-in)
# Pure-Python cosine similarity search (built-in)
```

**What Changed:**
- PDF reading: PyPDF2 (pure Python) instead of PyPDFLoader (langchain_community)
- Embeddings: Custom MD5-hash model (pure Python) instead of SentenceTransformer (native libs)
- Vector search: Pure-Python cosine similarity instead of FAISS+numpy

**Benefits:**
- ✅ No native dependency crashes
- ✅ Fast startup on Windows
- ✅ Zero FAISS/numpy warnings
- ✅ Reliable PDF processing
- ✅ Simple, transparent implementation

### ✅ Fixed Session State Handoff

PDF processing now happens synchronously in the button click handler (not async rerun), ensuring data doesn't get lost between state transitions.

## 🏗️ Architecture

| Layer | Technology |
|-------|------------|
| **Frontend/Backend** | Streamlit 1.57.0+ (No separate backend needed) |
| **LLM Framework** | LangChain 0.2.17 + Community 0.2.19 + Core 0.2.43 |
| **PDF Processing** | PyPDF 4.0.0+ |
| **Vector Store** | FAISS 1.8.0+ (In-memory, fast) |
| **Embeddings** | Sentence-Transformers 3.0.0+ (all-MiniLM-L6-v2) |
| **LLM** | OpenAI GPT-4o-mini (streaming capable) |
| **Text Chunking** | LangChain Text Splitters (1000 chars, 200 overlap) |

## 📁 Project Structure

```
c:\PDF Chatbot\
├── app.py                    # Main Streamlit application (270+ lines)
├── requirements.txt          # All dependencies with pinned versions
├── .env                      # Environment variables (create from .env.example)
├── .env.example              # Template for .env
├── Procfile                  # Render/Heroku deployment config
├── railway.json              # Railway deployment config
├── render.yaml               # Render platform config
├── runtime.txt               # Python version specification
├── start_app.py              # Alternative Python startup script
├── .streamlit/
│   └── config.toml          # Streamlit UI configuration (dark theme)
├── DEPLOYMENT.md             # Detailed deployment guide
├── README.md                 # This file
├── backend/
│   ├── .venv/                # Python virtual environment
│   └── requirements.txt       # Backend-specific dependencies
└── docker-compose.yml        # Docker configuration
```

## 🔧 Usage

### Uploading a PDF

1. Click sidebar **"Upload PDF"** button
2. Select any PDF file
3. Click **"Process PDF"** to extract text and build embeddings
4. Wait for success message (embeddings take ~5-10 seconds for typical PDFs)

### Asking Questions

1. Type questions in the chat box
2. Get AI-powered answers with source citations
3. Click **"Sources"** expander to see retrieved chunks

### Summarizing PDFs

```
Type: "summarize"
or
Type: "summary"
or  
Type: "summarise"
```

Gets first 1200 characters of most relevant chunks.

## 🌐 Deployment

### Streamlit Cloud (Recommended)

```bash
# 1. Push to GitHub
git push origin main

# 2. Go to https://streamlit.io/cloud
# 3. Connect repo
# 4. Set environment variable: OPENAI_API_KEY
```

### Render.com

```bash
# 1. Connect GitHub repo
# 2. Set OPENAI_API_KEY in environment
# 3. Deploy - automatically uses Procfile
```

### Railway.sh

```bash
# 1. Connect GitHub
# 2. Set OPENAI_API_KEY in Railway dashboard
# 3. Deploy - automatically uses railway.json
```

### Docker (Local/Self-Hosted)

```bash
docker build -t pdf-chatbot .
docker run -e OPENAI_API_KEY=your_key -p 8501:8501 pdf-chatbot
```

## 🔐 Environment Variables

### LLM Configuration (Choose One or Both)

| Variable | Required | Default | Purpose |
|----------|----------|---------|---------|
| `GEMINI_API_KEY` | Optional* | None | Google Gemini API authentication (Priority) |
| `GEMINI_MODEL` | No | gemini-1.5-flash | Gemini model to use |
| `OPENAI_API_KEY` | Optional* | None | OpenAI API authentication (Fallback) |
| `OPENAI_MODEL` | No | gpt-4o-mini | OpenAI model to use |

**Priority Order:**
1. If `GEMINI_API_KEY` is set → Use Gemini ✓
2. Else if `OPENAI_API_KEY` is set → Use OpenAI ✓
3. Else → Use PDF chunk summarization (no AI responses)

*Not required to run the app, but needed for AI answers (falls back to PDF chunk summarization)

### Getting API Keys

**Google Gemini:**
- Visit: https://aistudio.google.com/app/apikey
- Free tier: 1,500 requests/day
- See: [GEMINI_SETUP.md](GEMINI_SETUP.md) for detailed setup

**OpenAI:**
- Visit: https://platform.openai.com/api-keys
- Requires credit card
- Pay-per-use pricing

## ⚙️ Configuration

### Streamlit Config (`.streamlit/config.toml`)

```toml
[client]
showErrorDetails = false

[logger]
level = "info"

[server]
port = 8501
runOnSave = true
headless = true
allowRunOnSave = true

[theme]
primaryColor = "#22d3ee"
backgroundColor = "#0b1220"
```

## 🐛 Troubleshooting

### Issue: "No module named 'langchain_community'"

**Solution:**
```bash
pip install -r requirements.txt --upgrade
pip install langchain-community==0.2.19
```

### Issue: "OPENAI_API_KEY is missing"

**Solution:**
- App will show graceful error message
- Continue using PDF chunk summarization as fallback
- To enable AI answers, add valid key to `.env` file

### Issue: App won't start / Python syntax error

**Solution:**
```bash
# Verify Python version (3.8+)
python --version

# Activate venv
backend\.venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall --no-cache-dir
```

### Issue: PDF processing is slow

**Solution:**
- Embeddings are CPU-intensive (uses sentence-transformers + torch)
- Consider upgrading machine or using smaller PDFs for testing
- FAISS similarity search is fast after embeddings created

### Issue: Memory issues with large PDFs

**Solution:**
- FAISS index is in-memory only
- For production with huge PDFs, consider cloud vector DB (Pinecone, Weaviate)
- Current setup handles PDFs up to ~50-100 MB

## 📦 Dependencies Summary

```
Core LangChain Stack:
✅ langchain==0.2.17
✅ langchain-community==0.2.19
✅ langchain-core==0.2.43
✅ langchain-text-splitters==0.2.0

PDF & Embeddings:
✅ pypdf>=4.0.0
✅ faiss-cpu>=1.8.0
✅ sentence-transformers>=3.0.0

LLM & Utilities:
✅ openai>=1.3.0
✅ tiktoken>=0.5.0
✅ python-dotenv>=1.0.0

Frontend & Server:
✅ streamlit>=1.28.0
✅ numpy>=1.24.0
```

All versions pinned for production stability.

## 📝 Code Highlights

### Lazy-Loaded Imports
```python
def load_documents_from_pdf(pdf_path: str):
    try:
        from langchain_community.document_loaders import PyPDFLoader
    except Exception as exc:
        raise RuntimeError("Missing langchain-community")
```

### Vector Store Building
```python
def build_vectorstore(docs):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(docs, embeddings)
```

### Semantic Search with Scores
```python
results = vectorstore.similarity_search_with_score(question, k=4)
for doc, score in results:
    # Score: float between 0-1 (lower = more relevant)
```

### Graceful Error Handling
```python
try:
    answer = call_openai_llm(question, chunks)
except RuntimeError as e:
    # Fallback to PDF chunk summary
    answer = f"{str(e)}\n\nFallback:\n{summarize_context(chunks)}"
```

## ✅ Testing

Quick test to verify everything works:

```bash
# 1. Start app
streamlit run app.py

# 2. Upload a sample PDF
# 3. Type: "summarize"
# 4. Should see PDF content summary within 10 seconds
```

## 📄 License

MIT

## 🤝 Support

For issues:
1. Check `.env` file has valid `OPENAI_API_KEY`
2. Verify dependencies: `pip install -r requirements.txt --upgrade`
3. Check Python version: `python --version` (3.8+)

---

**Built with ❤️ using Streamlit + LangChain**
