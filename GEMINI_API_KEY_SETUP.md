# 🔑 Gemini API Key Setup Guide

## ✅ Local Setup (Done)

Your Gemini API key is already configured locally in `.env`:
```
GEMINI_API_KEY=AIzaSyCebul9V-6SAAm617oIe8nXoxJwbGUA3dk
```

**Status**: ✅ LOADED AND WORKING

---

## 🚀 Streamlit Cloud Setup (Next Step)

When you deploy your PDF Chatbot to Streamlit Cloud, the app needs access to your Gemini API key through Streamlit's Secrets manager.

### Step-by-Step Instructions:

#### 1. Deploy to Streamlit Cloud First
- Go to https://streamlit.io/cloud
- Click "New app"
- Select: `shikhar3dev/PDF-CHATBOT`
- Branch: `main`
- File: `app.py`
- Click "Deploy"

#### 2. Once App is Deployed, Configure Secrets
1. In your Streamlit Cloud dashboard, find your deployed app
2. Click the **⋮ (three dots)** menu in top-right
3. Select **"Settings"**
4. Click the **"Secrets"** tab

#### 3. Add Your Gemini API Key
In the Secrets text area, paste:
```
GEMINI_API_KEY="AIzaSyCebul9V-6SAAm617oIe8nXoxJwbGUA3dk"
```

#### 4. Save & Redeploy
- Click **"Save"**
- Streamlit Cloud will automatically redeploy with your secret
- App will be live with Gemini API access

---

## 📝 Why This Matters

**Local (.env file)**:
- Used for development on your machine
- Protected by `.gitignore` (never committed to GitHub)
- Contains real API keys for testing

**Streamlit Cloud (Secrets)**: 
- Used for the live deployed app
- Encrypted and managed by Streamlit
- Separate from your code repository
- Never visible in logs

---

## 🧪 Test Your Setup

### Local Test (Before Deployment)
The app is ready to test locally with Gemini:
```
cd "c:\PDF Chatbot"
streamlit run app.py
```

Then:
1. Upload a small test PDF
2. Ask a question
3. Gemini should respond

### After Streamlit Cloud Deployment
Once deployed and secrets added:
1. Visit your app URL
2. Upload a PDF
3. Ask questions
4. Gemini should work on the live app

---

## ⚠️ Important Security Notes

- **Never commit `.env`** - It's in `.gitignore` ✅ (protected)
- **Never share your API key** publicly
- **Streamlit Secrets are encrypted** at rest
- **Use separate keys** for development and production if possible

---

## 🆘 Troubleshooting

### "Quota exceeded" error?
- Gemini has free tier rate limits
- Error will pass after quota resets (~1 minute)
- Try again later

### "API key invalid" after deployment?
- Verify you copied the key exactly (no extra spaces)
- Check Secrets tab shows the key (it will be masked as •••••)
- Try redeploying the app

### App works locally but not on Streamlit Cloud?
- Confirm Secrets are saved (click Save button)
- App must redeploy after adding secrets (happens automatically)
- Check Streamlit logs in the app settings

---

## 📚 What Your App Does With Gemini

1. **Reads PDFs** - Extracts text using PyPDF2
2. **Creates embeddings** - Generates text embeddings
3. **Searches content** - Finds relevant PDF sections
4. **Calls Gemini** - Sends relevant sections + your question
5. **Returns Answer** - Shows AI response with citations

**No data is stored** - Everything happens in real-time.

---

## 🎯 Next Steps

1. ✅ Gemini key is in local `.env` (DONE)
2. ⏳ Deploy to Streamlit Cloud
3. ⏳ Add key to Streamlit Secrets
4. ⏳ Test with a sample PDF
5. ⏳ Share your live app URL!

---

## 📊 API Usage

**Free Tier Rates:**
- 15 requests per minute
- 1 million tokens per day
- Resets daily at midnight UTC

**For production use**, upgrade at: https://ai.google.dev/pricing

---

**Ready to deploy?** Go to https://streamlit.io/cloud and click "New app"!
