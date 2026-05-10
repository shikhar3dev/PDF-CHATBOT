import os
import uuid
from typing import Optional, Dict, Any

# Try to use LangChain LLM chain if available, otherwise fall back to a simple summarizer
def _langchain_available():
    try:
        import langchain  # noqa: F401
        return True
    except Exception:
        return False


CONVERSATIONS: Dict[str, list] = {}


def answer_question(question: str, session_id: Optional[str] = None, top_k: int = 4) -> Dict[str, Any]:
    if not session_id:
        session_id = str(uuid.uuid4())
    CONVERSATIONS.setdefault(session_id, [])

    CONVERSATIONS[session_id].append({"role": "user", "text": question})

    if _langchain_available():
        from langchain.chat_models import ChatOpenAI
        from langchain.chains import RetrievalQA
        from .vectorstore import get_vectorstore

        model_name = os.getenv("LLM_MODEL", "gpt-4o-mini")
        llm = ChatOpenAI(model=model_name, temperature=0.0)
        vs = get_vectorstore()
        # Use LangChain retriever if available
        try:
            retriever = vs.as_retriever(search_type="similarity", search_kwargs={"k": top_k})
            qa = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever, return_source_documents=True)
            out = qa({"query": question})
            answer_text = out.get("result") if isinstance(out, dict) else str(out)
            source_docs = out.get("source_documents", []) if isinstance(out, dict) else []
            sources = []
            for doc in source_docs:
                meta = getattr(doc, "metadata", {}) or {}
                sources.append({"source": meta.get("source"), "content": getattr(doc, "page_content", None)})
        except Exception:
            # fallback to simple retrieval + concat
            from .vectorstore import get_vectorstore
            vs = get_vectorstore()
            results = vs.similarity_search_with_score(question, k=top_k)
            texts = [r.page_content if hasattr(r, 'page_content') else getattr(r, 'page_content', str(r)) for r, _ in results]
            answer_text = "\n---\n".join(texts)
            sources = [{"source": getattr(r, 'metadata', {}).get('source') if hasattr(r, 'metadata') else None, "content": (r.page_content if hasattr(r, 'page_content') else None)} for r, _ in results]

    else:
        # Simple fallback: retrieve top chunks and return them as the "answer"
        from .vectorstore import get_vectorstore
        vs = get_vectorstore()
        results = vs.similarity_search_with_score(question, k=top_k)
        texts = [getattr(r, 'page_content', str(r)) for r, _ in results]
        answer_text = "\n\n---\n\n".join(texts) if texts else "I couldn't find relevant content."
        sources = []
        for r, _ in results:
            meta = getattr(r, 'metadata', {}) if hasattr(r, 'metadata') else {}
            sources.append({"source": meta.get('source'), "content": getattr(r, 'page_content', None)})

    CONVERSATIONS[session_id].append({"role": "ai", "text": answer_text})

    return {"session_id": session_id, "answer": answer_text, "sources": sources, "history": CONVERSATIONS[session_id]}
