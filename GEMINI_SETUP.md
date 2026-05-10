# Google Gemini API Setup Guide

## Overview

Your AI PDF Chatbot now supports **Google Gemini API** as an alternative to OpenAI. If you have a Gemini API key configured, it will be preferred over OpenAI.

## Priority

1. **Gemini API** (if `GEMINI_API_KEY` is set) - Primary choice
2. **OpenAI API** (if `OPENAI_API_KEY` is set) - Fallback
3. **PDF Chunk Summarization** (if no API keys) - Final fallback

## Getting a Gemini API Key

### Step 1: Go to Google AI Studio
- Visit: https://aistudio.google.com/app/apikey
- Sign in with your Google account

### Step 2: Create API Key
1. Click "Create API Key"
2. Select "Create API key in new project" or use existing project
3. Copy the generated API key

### Step 3: Secure Your Key
⚠️ **NEVER share your API key publicly!**
- Keep it private in `.env` files
- Don't commit `.env` to version control
- Rotate if accidentally exposed

## Configuring Gemini

### Step 1: Update `.env` File

Edit `c:\PDF Chatbot\.env`:

```env
# Optional: OpenAI (will be skipped if Gemini is configured)
OPENAI_API_KEY=your_openai_key
OPENAI_MODEL=gpt-4o-mini

# Required: Google Gemini
GEMINI_API_KEY=YOUR_ACTUAL_GEMINI_API_KEY_HERE
GEMINI_MODEL=gemini-1.5-flash
```

### Step 2: Install Dependencies

```bash
cd "c:\PDF Chatbot"
pip install -r requirements.txt
```

The package `google-generativeai>=0.4.0` will be installed.

## Available Gemini Models

### gemini-1.5-flash (Recommended)
- **Speed**: Fast ⚡
- **Cost**: Low 💰
- **Use Case**: Most tasks, real-time responses
- **Best for**: PDF Q&A, summaries

### gemini-1.5-pro
- **Speed**: Slower (few secs more)
- **Cost**: Higher
- **Use Case**: Complex reasoning, detailed analysis
- **Best for**: Technical questions, research papers

### gemini-2.0-flash (Latest)
- **Speed**: Very fast ⚡⚡
- **Cost**: Low 💰
- **Use Case**: Production workloads
- **Status**: Recently released

## Usage

### Run the App with Gemini

```bash
cd "c:\PDF Chatbot"
streamlit run app.py
```

The app will:
1. Check for `GEMINI_API_KEY` → Use Gemini ✓
2. If not set, check for `OPENAI_API_KEY` → Use OpenAI
3. If neither set → Use PDF chunk summarization (no AI responses)

### Example Workflow

1. **Upload a PDF**
   - Sidebar: "Select a PDF"
   - Click "Process PDF"
   - Wait for embeddings

2. **Ask a Question**
   - Chat box: "What is this document about?"
   - Gemini processes and responds
   - Sources displayed with scores

3. **Get Summary**
   - Type: "summarize"
   - Returns instant summary from chunks
   - No API call needed

## Pricing

### Gemini API (Free Tier)
- **Monthly**: Up to 1,500 requests/day (free)
- **After free tier**: Charged per 1M tokens

### Gemini API (Paid)
- **Input**: $0.075 per 1M tokens
- **Output**: $0.30 per 1M tokens
- **Typical PDF Q&A**: ~500-2000 tokens per request

### Cost Estimation
- Small PDF: 100 questions = ~$0.10-0.50
- Medium PDF: 1000 questions = ~$1-5
- Large PDF: 10000 questions = ~$10-50

## Troubleshooting

### "Missing dependency: google-generativeai"
```bash
pip install google-generativeai
```

### "Gemini request failed"
- Verify API key is correct: `Settings > API keys`
- Check rate limits (1500 req/day free tier)
- Ensure internet connection active
- Review error message for details

### "No LLM API key configured"
- Add `GEMINI_API_KEY` to `.env` file
- Or add `OPENAI_API_KEY` as fallback
- Or use PDF chunk summarization

### Still Raising Errors?
1. Check `.env` file syntax (no spaces around `=`)
2. Verify Streamlit reload: `Ctrl+C` then restart
3. Check API key is active in Google AI Studio
4. Look at Streamlit terminal for error details

## Switching Between Gemini and OpenAI

### To Use Gemini (Priority)
```env
GEMINI_API_KEY=your_gemini_key
OPENAI_API_KEY=your_openai_key  # Optional
```

### To Use OpenAI Only
```env
# Comment out or remove GEMINI_API_KEY
# GEMINI_API_KEY=your_gemini_key

OPENAI_API_KEY=your_openai_key
```

### To Use PDF Summarization Only
```env
# Comment out both API keys
# GEMINI_API_KEY=your_gemini_key
# OPENAI_API_KEY=your_openai_key
```

## Features with Gemini

✅ **Instant Q&A** - Get answers from PDFs  
✅ **Multi-turn Chat** - Conversation history  
✅ **Source Attribution** - See which PDF chunks were used  
✅ **PDF Summarization** - Type "summarize" for instant summaries  
✅ **Fallback Support** - Works without API key (uses chunk summaries)  
✅ **Modern UI** - Dark theme, responsive design  

## Advanced: Custom Models

### Use Different Gemini Models

Edit `.env`:
```env
GEMINI_MODEL=gemini-2.0-flash
# or
GEMINI_MODEL=gemini-1.5-pro
```

### API Reference
- Docs: https://ai.google.dev/
- Models: https://ai.google.dev/models
- Python SDK: https://github.com/google-ai-python-client

## Rate Limits

### Free Tier (Gemini)
- Requests: 1,500 per day
- RPM: 2 requests per minute
- Tokens: Limited

### Paid Tier
- Requests: Unlimited
- RPM: 1,000+ (based on project)
- Tokens: As needed

## Migration from OpenAI to Gemini

1. Get Gemini API key from https://aistudio.google.com/app/apikey
2. Add to `.env`: `GEMINI_API_KEY=your_key`
3. Restart Streamlit: `Ctrl+C` then `streamlit run app.py`
4. No code changes needed! App handles it automatically

## More Resources

- **Google AI Studio**: https://aistudio.google.com
- **API Docs**: https://ai.google.dev/
- **Python SDK**: https://github.com/google-ai-python-client
- **Pricing**: https://ai.google.dev/pricing
- **Models List**: https://ai.google.dev/models

---

**Enjoy using Gemini with your AI PDF Chatbot!** 🚀
