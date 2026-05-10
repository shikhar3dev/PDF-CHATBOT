#!/usr/bin/env python3
"""Debug script to test PDF processing pipeline step-by-step."""
import os
import sys
import time
import tempfile

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault("HF_HUB_READ_TIMEOUT", "60")
os.environ.setdefault("HF_HOME", os.path.join(tempfile.gettempdir(), "huggingface_cache"))

print("=" * 60)
print("PDF PROCESSING DEBUG SCRIPT")
print("=" * 60)

# Step 1: Test imports
print("\n[Step 1] Testing imports...")
try:
    from langchain_community.document_loaders import PyPDFLoader
    print("✓ PyPDFLoader imported")
except Exception as e:
    print(f"✗ PyPDFLoader import failed: {e}")
    sys.exit(1)

try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    print("✓ RecursiveCharacterTextSplitter imported")
except Exception as e:
    print(f"✗ RecursiveCharacterTextSplitter import failed: {e}")
    sys.exit(1)

try:
    from sentence_transformers import SentenceTransformer
    print("✓ SentenceTransformer imported")
except Exception as e:
    print(f"✗ SentenceTransformer import failed: {e}")
    sys.exit(1)

try:
    from langchain_community.vectorstores import FAISS
    print("✓ FAISS imported")
except Exception as e:
    print(f"✗ FAISS import failed: {e}")
    sys.exit(1)

# Step 2: Load test PDF
print("\n[Step 2] Loading PDF...")
pdf_path = r"c:\PDF Chatbot\backend\uploads\Shikhar Singh Resume.pdf"
if not os.path.exists(pdf_path):
    print(f"✗ PDF not found at {pdf_path}")
    sys.exit(1)

print(f"Found PDF: {pdf_path}")
print(f"File size: {os.path.getsize(pdf_path)} bytes")

try:
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()
    print(f"✓ PDF loaded: {len(docs)} pages")
    if docs:
        print(f"  First page preview: {docs[0].page_content[:100]}...")
except Exception as e:
    print(f"✗ PDF loading failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 3: Split documents
print("\n[Step 3] Splitting documents...")
try:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    split_docs = splitter.split_documents(docs)
    print(f"✓ Documents split: {len(split_docs)} chunks")
    if split_docs:
        print(f"  First chunk preview: {split_docs[0].page_content[:100]}...")
except Exception as e:
    print(f"✗ Document splitting failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 4: Load embeddings model
print("\n[Step 4] Loading embeddings model...")
try:
    print("  Downloading SentenceTransformer model...")
    embeddings_model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2",
        device="cpu"
    )
    print("✓ Embeddings model loaded")
except Exception as e:
    print(f"✗ Embeddings model loading failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 5: Create embeddings
print("\n[Step 5] Creating embeddings...")
try:
    texts = [doc.page_content for doc in split_docs]
    print(f"  Encoding {len(texts)} text chunks...")
    
    start_time = time.time()
    embeddings_list = embeddings_model.encode(texts, show_progress_bar=False)
    elapsed = time.time() - start_time
    
    print(f"✓ Embeddings created: {len(embeddings_list)} vectors")
    print(f"  Embedding shape per vector: {embeddings_list[0].shape if len(embeddings_list) > 0 else 'N/A'}")
    print(f"  Time taken: {elapsed:.2f}s")
except Exception as e:
    print(f"✗ Embedding creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 6: Create custom embeddings wrapper
print("\n[Step 6] Creating custom embeddings wrapper...")
try:
    class CustomEmbeddings:
        """Custom embeddings wrapper for FAISS compatibility."""
        def __init__(self, model):
            self.model = model
        
        def embed_query(self, text):
            return self.model.encode(text).tolist()
        
        def embed_documents(self, texts):
            return self.model.encode(texts).tolist()
    
    embeddings_func = CustomEmbeddings(embeddings_model)
    print("✓ Custom embeddings wrapper created")
    
    # Test it
    test_embedding = embeddings_func.embed_query("test")
    print(f"  Test embedding shape: {len(test_embedding)}")
except Exception as e:
    print(f"✗ Custom embeddings wrapper creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 7: Create FAISS index
print("\n[Step 7] Creating FAISS index...")
try:
    start_time = time.time()
    vectorstore = FAISS.from_documents(split_docs, embeddings_func)
    elapsed = time.time() - start_time
    
    print(f"✓ FAISS index created")
    print(f"  Time taken: {elapsed:.2f}s")
except Exception as e:
    print(f"✗ FAISS index creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 8: Test similarity search
print("\n[Step 8] Testing similarity search...")
try:
    test_query = "What is the candidate's experience?"
    results = vectorstore.similarity_search_with_score(test_query, k=2)
    print(f"✓ Similarity search successful: {len(results)} results")
    for i, (doc, score) in enumerate(results):
        print(f"  Result {i+1} (score: {score:.4f}): {doc.page_content[:80]}...")
except Exception as e:
    print(f"✗ Similarity search failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 60)
print("✅ ALL STEPS COMPLETED SUCCESSFULLY!")
print("=" * 60)
