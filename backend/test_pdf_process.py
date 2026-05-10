#!/usr/bin/env python3
"""Test PDF processing pipeline step by step."""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault("HF_HUB_READ_TIMEOUT", "60")

print("=" * 70)
print("TESTING PDF PROCESSING PIPELINE")
print("=" * 70)

# Test 1: Imports
print("\n[Test 1] Testing imports...")
try:
    from langchain_community.document_loaders import PyPDFLoader
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from langchain_community.vectorstores import FAISS
    from sentence_transformers import SentenceTransformer
    print("✅ All imports successful")
except Exception as e:
    print(f"❌ Import failed: {e}")
    sys.exit(1)

# Test 2: Load PDF
print("\n[Test 2] Loading PDF...")
pdf_path = r"C:\PDF Chatbot\backend\uploads\Shikhar Singh Resume.pdf"
if not os.path.exists(pdf_path):
    print(f"❌ PDF not found at {pdf_path}")
    sys.exit(1)

try:
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()
    print(f"✅ PDF loaded: {len(docs)} pages")
except Exception as e:
    print(f"❌ PDF loading failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 3: Split documents
print("\n[Test 3] Splitting documents...")
try:
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    split_docs = splitter.split_documents(docs)
    print(f"✅ Documents split: {len(split_docs)} chunks")
except Exception as e:
    print(f"❌ Document splitting failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 4: Load embeddings model
print("\n[Test 4] Loading embeddings model...")
try:
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2", device="cpu")
    print("✅ Embeddings model loaded")
except Exception as e:
    print(f"❌ Model loading failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 5: Create embeddings
print("\n[Test 5] Creating embeddings...")
try:
    texts = [doc.page_content for doc in split_docs]
    embeddings = model.encode(texts, show_progress_bar=False)
    print(f"✅ Embeddings created: {len(embeddings)} vectors")
except Exception as e:
    print(f"❌ Embedding creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 6: Custom embeddings wrapper
print("\n[Test 6] Creating embeddings wrapper...")
try:
    class CustomEmbeddings:
        def __init__(self, model):
            self.model = model
        
        def embed_query(self, text):
            return self.model.encode(text).tolist()
        
        def embed_documents(self, texts):
            return self.model.encode(texts).tolist()
    
    embeddings_func = CustomEmbeddings(model)
    print("✅ Embeddings wrapper created")
except Exception as e:
    print(f"❌ Wrapper creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 7: Create FAISS index
print("\n[Test 7] Creating FAISS vectorstore...")
try:
    import time
    start = time.time()
    vectorstore = FAISS.from_documents(split_docs, embeddings_func)
    elapsed = time.time() - start
    print(f"✅ FAISS vectorstore created (took {elapsed:.2f}s)")
except Exception as e:
    print(f"❌ FAISS creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 8: Test similarity search
print("\n[Test 8] Testing similarity search...")
try:
    query = "What is the candidate's experience?"
    results = vectorstore.similarity_search_with_score(query, k=2)
    print(f"✅ Similarity search works: {len(results)} results found")
    for i, (doc, score) in enumerate(results):
        print(f"   Result {i+1} (score: {score:.4f}): {doc.page_content[:60]}...")
except Exception as e:
    print(f"❌ Similarity search failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 70)
print("✅ ALL TESTS PASSED - PDF PROCESSING WORKS!")
print("=" * 70)
