from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
from .ingest import ingest_pdf, search_query

app = FastAPI(title="AI PDF Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "./uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(('.pdf',)):
        raise HTTPException(status_code=400, detail="Only PDFs are supported")
    dest = os.path.join(UPLOAD_DIR, file.filename)
    with open(dest, "wb") as f:
        content = await file.read()
        f.write(content)
    # Kick off ingestion (sync for simplicity)
    ingest_pdf(dest)
    return {"filename": file.filename}


@app.post("/query")
async def query(q: dict):
    try:
        question = q.get("question")
        if not question:
            raise HTTPException(status_code=400, detail="question required")
        result = search_query(question, top_k=5)
        return JSONResponse(content=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



@app.post("/chat")
async def chat_endpoint(payload: dict):
    try:
        question = payload.get("question")
        session_id = payload.get("session_id")
        if not question:
            raise HTTPException(status_code=400, detail="question required")
        # lazy import: llm may have heavy imports; import at runtime so server can start in mock mode
        try:
            from .llm import answer_question as _answer_question
        except Exception:
            raise HTTPException(status_code=500, detail="LLM module load failed")
        result = _answer_question(question, session_id=session_id, top_k=5)
        return JSONResponse(content=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
