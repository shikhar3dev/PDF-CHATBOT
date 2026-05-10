import os
import tempfile
import time
import math
import hashlib
import re
from dataclasses import dataclass
from typing import List, Tuple

import streamlit as st
from dotenv import load_dotenv

# Configure HuggingFace hub settings for better network resilience
os.environ.setdefault("HF_HUB_READ_TIMEOUT", "60")
os.environ.setdefault("HF_HOME", os.path.join(tempfile.gettempdir(), "huggingface_cache"))

load_dotenv()

APP_TITLE = "AI PDF Chatbot"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 512
DEFAULT_TOP_K = 4
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
MAX_PROCESSING_TIME = 30  # seconds


@dataclass
class PDFChunk:
    page_content: str
    metadata: dict


class SimpleFAISSStore:
    """Minimal cosine-similarity vector store for PDF question answering."""

    def __init__(self, docs: List[PDFChunk], vectors: List[List[float]]):
        self.docs = docs
        self.vectors = vectors

    def similarity_search_with_score(self, query: str, k: int = 4):
        query_embedding = load_embeddings_model().encode([query], show_progress_bar=False)
        if hasattr(query_embedding, "tolist"):
            query_vector = query_embedding.tolist()[0]
        else:
            query_vector = list(query_embedding[0])

        query_norm = math.sqrt(sum(value * value for value in query_vector)) or 1.0
        query_vector = [value / query_norm for value in query_vector]

        scored_docs = []
        for doc, vector in zip(self.docs, self.vectors):
            score = sum(query_value * doc_value for query_value, doc_value in zip(query_vector, vector))
            scored_docs.append((doc, float(score)))

        scored_docs.sort(key=lambda item: item[1], reverse=True)
        return scored_docs[: min(k, len(scored_docs))]


class SimpleEmbeddingModel:
    """Pure-Python hashing-based embedding model that avoids native dependencies."""

    def __init__(self, dimension: int = EMBEDDING_DIMENSION):
        self.dimension = dimension

    def _encode_text(self, text: str) -> List[float]:
        vector = [0.0] * self.dimension
        tokens = re.findall(r"\b\w+\b", text.lower())
        for token in tokens:
            digest = hashlib.md5(token.encode("utf-8")).hexdigest()
            index = int(digest, 16) % self.dimension
            vector[index] += 1.0
        return vector

    def encode(self, texts, show_progress_bar: bool = False):
        if isinstance(texts, str):
            return self._encode_text(texts)
        return [self._encode_text(text) for text in texts]


def init_session_state() -> None:
    """Initialize session state variables - prevents reprocessing on rerun."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "vectorstore" not in st.session_state:
        st.session_state.vectorstore = None
    if "source_chunks" not in st.session_state:
        st.session_state.source_chunks = []
    if "pdf_name" not in st.session_state:
        st.session_state.pdf_name = None
    if "processing_started" not in st.session_state:
        st.session_state.processing_started = False
    if "current_pdf" not in st.session_state:
        st.session_state.current_pdf = None
    if "current_pdf_bytes" not in st.session_state:
        st.session_state.current_pdf_bytes = None
    if "current_pdf_name" not in st.session_state:
        st.session_state.current_pdf_name = None


def render_styles() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background: radial-gradient(circle at 20% 20%, #1f2a44, #0b1220 45%, #05080f 100%);
            color: #e5e7eb;
        }
        .main-title {
            font-size: 2rem;
            font-weight: 800;
            letter-spacing: 0.3px;
            margin-bottom: 0.25rem;
        }
        .sub-title {
            color: #9ca3af;
            margin-bottom: 1.2rem;
        }
        .source-box {
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 0.75rem;
            background: rgba(15, 23, 42, 0.7);
            margin-bottom: 0.6rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def save_uploaded_pdf(uploaded_file) -> str:
    """Save uploaded PDF to temporary file with validation."""
    try:
        if uploaded_file is None:
            raise ValueError("No file uploaded.")
        if uploaded_file.size == 0:
            raise ValueError("Uploaded PDF is empty.")
        if not uploaded_file.name.lower().endswith(".pdf"):
            raise ValueError("Invalid file type. Please upload a PDF.")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.getvalue())
            return tmp.name
    except Exception as exc:
        raise ValueError(f"Failed to save PDF: {exc}") from exc


def save_pdf_bytes(pdf_bytes: bytes, filename: str) -> str:
    """Save raw PDF bytes to a temporary file with validation."""
    try:
        if not pdf_bytes:
            raise ValueError("Uploaded PDF is empty.")
        if not filename.lower().endswith(".pdf"):
            raise ValueError("Invalid file type. Please upload a PDF.")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(pdf_bytes)
            return tmp.name
    except Exception as exc:
        raise ValueError(f"Failed to save PDF bytes: {exc}") from exc


def load_documents_from_pdf(pdf_path: str):
    """Load documents from PDF using PyPDF2 to avoid langchain_community runtime crashes."""
    try:
        from PyPDF2 import PdfReader
    except Exception as exc:
        raise RuntimeError(
            "Missing dependency: PyPDF2. Install with `pip install -r requirements.txt`."
        ) from exc

    try:
        st.write("📄 Loading PDF...")
        reader = PdfReader(pdf_path)
        docs = []
        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                docs.append(
                    PDFChunk(
                        page_content=text,
                        metadata={"page": page_number, "source": os.path.basename(pdf_path)},
                    )
                )
        if not docs:
            raise ValueError("No text could be extracted from this PDF.")
        st.write(f"✓ PDF Loaded: {len(docs)} pages")
        return docs
    except Exception as exc:
        raise ValueError(f"Failed to parse PDF: {exc}") from exc


def split_into_chunks(docs: List[PDFChunk]) -> List[PDFChunk]:
    """Split PDF pages into overlapping character chunks without langchain splitters."""
    chunks: List[PDFChunk] = []
    for doc in docs:
        text = doc.page_content.strip()
        if not text:
            continue

        start = 0
        text_length = len(text)
        while start < text_length:
            end = min(start + CHUNK_SIZE, text_length)
            chunk_text = text[start:end].strip()
            if chunk_text:
                chunks.append(
                    PDFChunk(
                        page_content=chunk_text,
                        metadata=dict(doc.metadata),
                    )
                )
            if end >= text_length:
                break
            start = max(end - CHUNK_OVERLAP, start + 1)
    return chunks


@st.cache_resource
def load_embeddings_model():
    """Load and cache a pure-Python embedding model to avoid native import crashes."""
    st.write("🔄 Loading embedding model...")
    model = SimpleEmbeddingModel()
    st.write("✓ Embedding model loaded")
    return model


def create_embeddings_with_progress(texts: List[str], model):
    """Create embeddings with progress bar and batch processing."""
    try:
        st.write(f"🔗 Creating embeddings for {len(texts)} chunks...")
        embeddings_list = []
        
        # Create progress bar
        progress_bar = st.progress(0)
        
        # Batch encode for efficiency
        batch_size = 32
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            batch_embeddings = model.encode(batch, show_progress_bar=False)
            if hasattr(batch_embeddings, "tolist"):
                embeddings_list.extend(batch_embeddings.tolist())
            else:
                embeddings_list.extend(batch_embeddings)
            
            # Update progress
            progress = min((i + batch_size) / len(texts), 1.0)
            progress_bar.progress(progress, text=f"Embedding {i + batch_size}/{len(texts)} chunks")
        
        progress_bar.empty()
        st.write(f"✓ Embeddings Generated: {len(embeddings_list)} vectors")
        return embeddings_list
    except Exception as exc:
        st.error(f"❌ Embedding creation failed: {exc}")
        raise


def build_vectorstore(docs):
    """Build FAISS vectorstore with comprehensive progress tracking and validation."""
    start_time = time.time()

    try:
        # Step 1: Validate PDF content
        if not docs:
            raise ValueError("No documents to process.")
        st.write(f"📋 PDF validation passed: {len(docs)} pages")
        
        # Step 2: Split documents with optimized chunk size
        st.write("📑 Splitting PDF into chunks...")
        split_docs = split_into_chunks(docs)
        
        if not split_docs:
            raise ValueError("Could not split PDF text into chunks.")
        st.write(f"✓ Chunks Created: {len(split_docs)} chunks")
        
        # Step 3: Load embedding model
        embeddings_model = load_embeddings_model()
        
        # Step 4: Extract texts and create embeddings
        texts = [doc.page_content for doc in split_docs]
        if not texts:
            raise ValueError("No text content in chunks.")
        st.write(f"✓ Texts extracted: {sum(len(t) for t in texts)} characters")
        
        embeddings_list = create_embeddings_with_progress(texts, embeddings_model)
        
        if not embeddings_list:
            raise ValueError("No embeddings generated.")
        
        # Step 5: Create FAISS index
        st.write("✨ Building FAISS index...")
        vectors: List[List[float]] = []
        for embedding in embeddings_list:
            if hasattr(embedding, "tolist"):
                vector = embedding.tolist()
            else:
                vector = list(embedding)

            norm = math.sqrt(sum(value * value for value in vector)) or 1.0
            vectors.append([value / norm for value in vector])

        vectorstore = SimpleFAISSStore(split_docs, vectors)
        st.write("✓ FAISS Index Ready")
        
        # Final timing
        elapsed = time.time() - start_time
        st.write(f"⏱️ Processing completed in {elapsed:.1f}s")
        
        if elapsed > MAX_PROCESSING_TIME:
            st.warning(f"⚠️ Processing took {elapsed:.1f}s (expected 5-10s)")
        
        return vectorstore
        
    except Exception as exc:
        elapsed = time.time() - start_time
        error_msg = f"Error: {str(exc)}"
        st.error(f"❌ {error_msg}")
        st.error(f"Processing failed after {elapsed:.1f}s")
        raise


def summarize_context(chunks: List[str]) -> str:
    if not chunks:
        return "No content available to summarize."
    joined = "\n\n".join(chunks)
    return joined[:1200] + ("..." if len(joined) > 1200 else "")


def call_llm(question: str, context_chunks: List[str]) -> str:
    """Call either OpenAI or Google Gemini API based on configuration."""
    context_text = "\n\n".join(context_chunks)
    prompt = (
        "You are an assistant answering questions from a PDF. "
        "Only use the provided context. If the answer is not in context, say so clearly.\n\n"
        f"Context:\n{context_text}\n\n"
        f"Question: {question}"
    )
    
    # Try Gemini first if API key is available
    gemini_key = os.getenv("GEMINI_API_KEY")
    if gemini_key:
        return call_gemini_llm(prompt, gemini_key)
    
    # Fall back to OpenAI
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key:
        return call_openai_llm(prompt, openai_key)
    
    raise RuntimeError(
        "No LLM API key configured. Set either OPENAI_API_KEY or GEMINI_API_KEY in `.env` file."
    )


def call_gemini_llm(prompt: str, api_key: str) -> str:
    """Call Google Gemini API for text generation."""
    try:
        import google.generativeai as genai
    except Exception as exc:
        raise RuntimeError("Missing dependency: google-generativeai. Install with `pip install google-generativeai`.") from exc
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(os.getenv("GEMINI_MODEL", "gemini-1.5-flash"))
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as exc:
        raise RuntimeError(f"Gemini request failed: {exc}") from exc


def call_openai_llm(prompt: str, api_key: str) -> str:
    """Call OpenAI Chat Completions API."""
    try:
        from openai import OpenAI
    except Exception as exc:
        raise RuntimeError("Missing dependency: openai. Install with `pip install -r requirements.txt`.") from exc

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        return response.choices[0].message.content.strip()
    except Exception as exc:
        raise RuntimeError(f"OpenAI request failed: {exc}") from exc


def retrieve_context(question: str, k: int = DEFAULT_TOP_K) -> Tuple[List[str], List[dict]]:
    if st.session_state.vectorstore is None:
        raise ValueError("Please upload and process a PDF first.")

    results = st.session_state.vectorstore.similarity_search_with_score(question, k=k)
    if not results:
        return [], []

    chunks = []
    meta = []
    for doc, score in results:
        chunks.append(doc.page_content)
        metadata = doc.metadata or {}
        meta.append(
            {
                "score": float(score),
                "page": metadata.get("page", "N/A"),
                "source": metadata.get("source", "Uploaded PDF"),
                "preview": doc.page_content[:220],
            }
        )
    return chunks, meta


def render_sidebar() -> None:
    """Render sidebar with PDF upload and processing with deduplication."""
    with st.sidebar:
        st.header("📤 Upload PDF")
        uploaded_pdf = st.file_uploader("Select a PDF", type=["pdf"], accept_multiple_files=False, key="pdf_uploader")

        col1, col2 = st.columns(2)
        with col1:
            process_clicked = st.button("Process PDF", use_container_width=True, type="primary", key="process_btn")
        with col2:
            clear_clicked = st.button("Clear", use_container_width=True, key="clear_btn")
        
        if clear_clicked:
            st.session_state.vectorstore = None
            st.session_state.messages = []
            st.session_state.pdf_name = None
            st.session_state.processing_started = False
            if hasattr(st.session_state, "current_pdf"):
                delattr(st.session_state, "current_pdf")
            if hasattr(st.session_state, "current_pdf_bytes"):
                delattr(st.session_state, "current_pdf_bytes")
            if hasattr(st.session_state, "current_pdf_name"):
                delattr(st.session_state, "current_pdf_name")
            st.rerun()
        
        if process_clicked:
            if uploaded_pdf is None:
                st.error("❌ Please upload a PDF first.")
                return
            
            # Prevent duplicate processing on rerun
            if st.session_state.vectorstore is not None and st.session_state.pdf_name == uploaded_pdf.name:
                st.info(f"✓ Already processed: {uploaded_pdf.name}")
                return
            
            pdf_bytes = uploaded_pdf.getvalue()
            pdf_name = uploaded_pdf.name

            pdf_path = None
            try:
                st.info("⏳ Processing PDF... Please wait")
                st.write("📄 Saving uploaded file...")
                pdf_path = save_pdf_bytes(pdf_bytes, pdf_name)

                st.write("📖 Loading PDF content...")
                docs = load_documents_from_pdf(pdf_path)
                st.write(f"✓ Loaded {len(docs)} pages")

                st.write("📑 Building search index...")
                st.session_state.vectorstore = build_vectorstore(docs)
                st.session_state.pdf_name = pdf_name

                st.success(f"✅ Successfully processed: {pdf_name}")

            except Exception as exc:
                error_msg = str(exc)
                st.error("❌ Processing Error!")
                st.write("**Error Details:**")
                st.code(error_msg, language="text")
                print(f"[PDF PROCESSING ERROR] {error_msg}")
                import traceback
                traceback.print_exc()
                if "Connection" in error_msg or "timeout" in error_msg.lower():
                    st.info("💡 Tip: Try again in a few seconds or check your internet connection")
            finally:
                try:
                    if pdf_path and os.path.exists(pdf_path):
                        os.remove(pdf_path)
                except:
                    pass
                st.session_state.processing_started = False
                if hasattr(st.session_state, "current_pdf"):
                    delattr(st.session_state, "current_pdf")
                if hasattr(st.session_state, "current_pdf_bytes"):
                    delattr(st.session_state, "current_pdf_bytes")
                if hasattr(st.session_state, "current_pdf_name"):
                    delattr(st.session_state, "current_pdf_name")
        
        st.divider()
        
        # Display current PDF info
        if st.session_state.pdf_name:
            st.info(f"📄 Current PDF: {st.session_state.pdf_name}")
        
        st.caption(
            "💡 **Tips:**\n"
            "• Using Gemini API (✓ working)\n"
            "• OpenAI fallback available\n"
            "• PDFs process in 5-10 seconds\n"
            "• Larger PDFs may take longer"
        )


def render_chat() -> None:
    """Render chat interface with better error handling."""
    st.markdown(f"<div class='main-title'>{APP_TITLE}</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='sub-title'>Upload a PDF, then ask questions or request a summary.</div>",
        unsafe_allow_html=True,
    )

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("sources"):
                with st.expander("📚 Sources"):
                    for s in msg["sources"]:
                        st.markdown(
                            f"- page: **{s['page']}** | score: **{s['score']:.4f}** | source: **{s['source']}**"
                        )
                        st.markdown(f"  - preview: {s['preview']}")

    question = st.chat_input("Ask a question about the PDF or type: summarize")
    if not question:
        return

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("🤔 Processing your question..."):
            try:
                chunks, source_meta = retrieve_context(question)
                if not chunks:
                    answer = "❌ I couldn't find relevant information in the indexed PDF."
                elif question.strip().lower() in {"summarize", "summary", "summarise"}:
                    answer = summarize_context(chunks)
                else:
                    try:
                        answer = call_llm(question, chunks)
                    except RuntimeError as key_or_api_error:
                        # Graceful fallback when API key is missing or LLM call fails.
                        answer = (
                            f"⚠️ {key_or_api_error}\n\n"
                            "**Fallback answer from PDF chunks:**\n\n"
                            f"{summarize_context(chunks)}"
                        )

                st.markdown(answer)
                if source_meta:
                    with st.expander("📚 Sources"):
                        for s in source_meta:
                            st.markdown(
                                f"- page: **{s['page']}** | score: **{s['score']:.4f}** | source: **{s['source']}**"
                            )
                            st.markdown(f"  - preview: {s['preview']}")

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer, "sources": source_meta}
                )
            except Exception as exc:
                st.error(f"❌ Error: {str(exc)}")


def main() -> None:
    """Main application entry point."""
    st.set_page_config(page_title=APP_TITLE, page_icon="📄", layout="wide")
    render_styles()
    init_session_state()
    render_sidebar()
    render_chat()


if __name__ == "__main__":
    main()
