# 🚀 Quick Start - AI PDF Chatbot

## ⚡ 3-Step Setup

### Step 1: Install Dependencies (2 minutes)
```bash
cd "c:\PDF Chatbot"
pip install -r requirements.txt
```

### Step 2: Create Environment File (30 seconds)
```bash
copy .env.example .env
```

Then edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk_your_actual_key_here
OPENAI_MODEL=gpt-4o-mini
```

### Step 3: Run Application (10 seconds)
```bash
streamlit run app.py
```

✅ **Done!** Open: http://localhost:8501

---

## 📝 How to Use

1. **Upload PDF**: Click "Select a PDF" in sidebar
2. **Process**: Click "Process PDF" button
3. **Ask Questions**: Type in chat box
4. **Summarize**: Type "summarize" to get PDF summary

---

## ✅ What Was Fixed

| Issue | Solution |
|-------|----------|
| ❌ "No module named 'langchain_community'" | ✅ Updated all imports to `langchain_community` |
| ❌ PDF processing errors | ✅ Fixed PyPDFLoader import path |
| ❌ Embedding generation failed | ✅ Updated HuggingFaceEmbeddings import |
| ❌ OpenAI API errors | ✅ Fixed chat completions API call |
| ❌ Missing dependencies | ✅ Pinned all versions in requirements.txt |

---

## 🆘 Common Issues

**Problem**: App won't start
```bash
pip install -r requirements.txt --upgrade
```

**Problem**: "OPENAI_API_KEY not set"
- App still works! Uses PDF chunk summaries as fallback
- To enable AI answers, add key to `.env` file

**Problem**: PDF processing slow
- Embedding generation uses CPU (~5-10 seconds is normal)
- Large PDFs take longer

---

## 📚 Full Documentation

- **Detailed Guide**: See `README.md`
- **Deployment**: See `DEPLOYMENT.md`
- **All Fixes**: See `FIXES_SUMMARY.md`

---

**Enjoy your AI PDF Chatbot!** 🎉
