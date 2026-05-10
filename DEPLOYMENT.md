# AI PDF Chatbot - Deployment Guide

## ✅ Quick Start

### 1. Install Dependencies
```bash
cd c:\PDF Chatbot
python -m venv backend\.venv
backend\.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Create Environment File
Create a `.env` file in the root directory:
```
OPENAI_API_KEY=your_actual_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

### 3. Run the Streamlit App
```bash
streamlit run app.py
```

The app will be available at: `http://localhost:8501`

---

##  Features

- ✅ Upload PDF files (with validation for empty files & file type)
- ✅ Automatic text extraction using PyPDFLoader
- ✅ Vector embeddings using sentence-transformers
- ✅ FAISS vector store for semantic search
- ✅ Ask questions about PDF content
- ✅ Summarize PDFs (via "summarize" command)
- ✅ Display source chunks with confidence scores
- ✅ Graceful fallback when OPENAI_API_KEY is missing
- ✅ Modern dark UI with Tailwind-inspired styling
- ✅ Session state management for multi-turn conversations

---

## 🏗️ Architecture

**Backend**: Streamlit (Python)
- **LangChain Stack**: 
  - `langchain==0.2.17` - Core framework
  - `langchain-community==0.2.19` - Community integrations
  - `langchain-core==0.2.43` - Core types
  - `langchain-text-splitters==0.2.0` - Text chunking
  
- **Document Processing**:
  - `pypdf` - PDF text extraction
  - `langchain_community.document_loaders.PyPDFLoader` - PDF loading
  
- **Vector Search**:
  - `faiss-cpu` - Vector similarity
  - `sentence-transformers` - Embeddings generation
  - `langchain_community.vectorstores.FAISS` - Vector store
  - `langchain_community.embeddings.HuggingFaceEmbeddings` - Embedding model
  
- **LLM Integration**:
  - `openai` - GPT-4o-mini for Q&A
  
- **UI Framework**:
  - `streamlit` - Modern web interface

---

## 🚀 Deployment

### Streamlit Cloud
1. Push code to GitHub
2. Go to https://streamlit.io/cloud
3. Connect your repository
4. Set environment variable: `OPENAI_API_KEY`

### Render.com
```bash
# Procfile handles deployment automatically
# Set environment variable in Render dashboard: OPENAI_API_KEY
```

### Railway.sh
```bash
# railway.json configured for automatic deployment
# Set environment variable via Railway dashboard: OPENAI_API_KEY
```

---

## 📋 Requirements Met

- ✅ All langchain_community imports updated
- ✅ PDF upload with validation
- ✅ Vector embeddings auto-created
- ✅ Q&A functionality with embeddings
- ✅ Graceful error handling
- ✅ Clean modern UI
- ✅ Runs with: `streamlit run app.py`
- ✅ Multi-platform deployment ready

---

## 🔧 Troubleshooting

### "No module named 'langchain_community'"
```bash
pip install -r requirements.txt --upgrade
```

### "OPENAI_API_KEY not set"
The app will show a graceful message and use fallback PDF chunk summarization.

### App won't start
```bash
# Check Python version (3.8+)
python --version

# Verify venv activation
backend\.venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

