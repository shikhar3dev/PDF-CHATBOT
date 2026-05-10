#!/usr/bin/env python3
"""Minimal PDF processing test."""
import os
import sys

# Set environment variables
os.environ.setdefault("HF_HUB_READ_TIMEOUT", "60")

print("Starting PDF test...")
print(f"Python: {sys.executable}")
print(f"Version: {sys.version}")

try:
    from langchain_community.document_loaders import PyPDFLoader
    print("Step 1: PyPDFLoader - OK")
except Exception as e:
    print(f"Step 1: PyPDFLoader - FAILED: {e}")
    sys.exit(1)

try:
    pdf_path = r"C:\PDF Chatbot\backend\uploads\Shikhar Singh Resume.pdf"
    print(f"Step 2: Loading PDF from {pdf_path}")
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()
    print(f"Step 2: Loaded {len(docs)} pages - OK")
except Exception as e:
    print(f"Step 2: PDF loading - FAILED: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("Test completed successfully!")
