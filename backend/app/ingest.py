import os
from .vectorstore import get_vectorstore, persist_vectorstore

# optional pdfplumber
try:
    import pdfplumber
    _HAS_PDFPLUMBER = True
except Exception:
    _HAS_PDFPLUMBER = False

# LangChain optional imports
try:
    from langchain.text_splitter import CharacterTextSplitter
    from langchain.docstore.document import Document
    _HAS_LANGCHAIN = True
except Exception:
    _HAS_LANGCHAIN = False


def extract_text_from_pdf(path: str) -> str:
    texts = []
    try:
        if _HAS_PDFPLUMBER:
            with pdfplumber.open(path) as pdf:
                for page in pdf.pages:
                    texts.append(page.extract_text() or "")
        else:
            from PyPDF2 import PdfReader
            reader = PdfReader(path)
            for p in reader.pages:
                texts.append(p.extract_text() or "")
    except Exception:
        try:
            from PyPDF2 import PdfReader
            reader = PdfReader(path)
            for p in reader.pages:
                texts.append(p.extract_text() or "")
        except Exception:
            pass
    return "\n".join(texts)


def ingest_pdf(path: str):
    text = extract_text_from_pdf(path)
    docs = []
    if _HAS_LANGCHAIN:
        splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = splitter.split_text(text)
        for i, c in enumerate(chunks):
            docs.append(Document(page_content=c, metadata={"source": os.path.basename(path), "chunk": i}))
    else:
        # simple fallback: split by 2000 chars and create simple objects
        for i in range(0, len(text), 2000):
            chunk = text[i:i+2000]
            obj = type("Doc", (), {})()
            obj.page_content = chunk
            obj.metadata = {"source": os.path.basename(path), "chunk": i}
            docs.append(obj)

    vs = get_vectorstore()
    vs.add_documents(docs)
    persist_vectorstore(vs)


def search_query(question: str, top_k: int = 5):
    vs = get_vectorstore()
    results = vs.similarity_search_with_score(question, k=top_k)
    # Build response with sources
    items = []
    for doc, score in results:
        meta = getattr(doc, 'metadata', {})
        items.append({"text": getattr(doc, 'page_content', None), "score": float(score), "source": meta.get("source") if isinstance(meta, dict) else None})
    return {"query": question, "results": items}
