import os
import pickle
from typing import List

INDEX_PATH = os.getenv("FAISS_INDEX_PATH", "./faiss_index")
os.makedirs(INDEX_PATH, exist_ok=True)
INDEX_FILE = os.path.join(INDEX_PATH, "vectorstore.pkl")


# Try to use LangChain + FAISS when available, otherwise provide a simple fallback
def _langchain_available():
    try:
        import langchain  # noqa: F401
        return True
    except Exception:
        return False


if _langchain_available():
    from langchain.embeddings import OpenAIEmbeddings
    from langchain.vectorstores import FAISS
    from langchain.docstore.document import Document

    def _load_embeddings():
        return OpenAIEmbeddings()

    def get_vectorstore():
        emb = _load_embeddings()
        if os.path.exists(INDEX_FILE):
            with open(INDEX_FILE, "rb") as f:
                vs = pickle.load(f)
            return vs
        vs = FAISS.from_documents([], emb)
        return vs

    def persist_vectorstore(vs):
        with open(INDEX_FILE, "wb") as f:
            pickle.dump(vs, f)

else:
    # Simple in-memory fallback vector store using naive overlap scoring
    class SimpleDocument:
        def __init__(self, page_content: str, metadata: dict):
            self.page_content = page_content
            self.metadata = metadata

    class SimpleVectorStore:
        def __init__(self):
            self.docs: List[SimpleDocument] = []

        def add_documents(self, docs: List[SimpleDocument]):
            self.docs.extend(docs)

        def similarity_search_with_score(self, query: str, k: int = 5):
            q_terms = set(query.lower().split())
            scored = []
            for d in self.docs:
                d_terms = set(d.page_content.lower().split())
                score = len(q_terms & d_terms)
                scored.append((d, float(score)))
            scored.sort(key=lambda x: x[1], reverse=True)
            return scored[:k]

    def get_vectorstore():
        if os.path.exists(INDEX_FILE):
            try:
                with open(INDEX_FILE, "rb") as f:
                    return pickle.load(f)
            except Exception:
                pass
        return SimpleVectorStore()

    def persist_vectorstore(vs):
        try:
            with open(INDEX_FILE, "wb") as f:
                pickle.dump(vs, f)
        except Exception:
            pass
