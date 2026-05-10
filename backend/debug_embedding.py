import os
import sys
import tempfile

# Set timeout and cache before importing HuggingFace
os.environ["HF_HUB_READ_TIMEOUT"] = "30"
os.environ["HF_HOME"] = os.path.join(tempfile.gettempdir(), "huggingface_cache")

print("Step 1: Testing sentence_transformers import...")
try:
    from sentence_transformers import SentenceTransformer
    print("✓ SentenceTransformer imported successfully")
except Exception as e:
    print(f"✗ Failed to import: {e}")
    sys.exit(1)

print("\nStep 2: Loading embedding model (this may take a minute on first run)...")
try:
    print("  Loading sentence-transformers/all-MiniLM-L6-v2...")
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    print("✓ Model loaded successfully")
except Exception as e:
    print(f"✗ Model load failed: {e}")
    sys.exit(1)

print("\nStep 3: Testing embedding a sample text...")
try:
    sample_text = "This is a test document for embedding."
    result = model.encode(sample_text)
    print(f"✓ Embedding created: {len(result)} dimensions")
except Exception as e:
    print(f"✗ Embedding failed: {e}")
    sys.exit(1)

print("\n✅ All tests passed! Embedding system is working correctly.")
