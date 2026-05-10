import sys
print("Step 1: Testing core imports...")
try:
    from sentence_transformers import SentenceTransformer
    print("✓ SentenceTransformer OK")
except Exception as e:
    print(f"✗ SentenceTransformer failed: {e}")
    sys.exit(1)

try:
    from langchain_community.document_loaders import PyPDFLoader
    print("✓ PyPDFLoader OK")
except Exception as e:
    print(f"✗ PyPDFLoader failed: {e}")
    sys.exit(1)

try:
    from langchain_community.vectorstores import FAISS
    print("✓ FAISS OK")
except Exception as e:
    print(f"✗ FAISS failed: {e}")
    sys.exit(1)

try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    print("✓ RecursiveCharacterTextSplitter OK")
except Exception as e:
    print(f"✗ RecursiveCharacterTextSplitter failed: {e}")
    sys.exit(1)

print("\n✅ All core imports successful! Issue is in app.py logic.")

