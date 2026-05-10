#!/usr/bin/env python3
import sys

steps = [
    ("PyPDFLoader", "from langchain_community.document_loaders import PyPDFLoader"),
    ("RecursiveCharacterTextSplitter", "from langchain_text_splitters import RecursiveCharacterTextSplitter"),
    ("FAISS", "from langchain_community.vectorstores import FAISS"),
    ("SentenceTransformer", "from sentence_transformers import SentenceTransformer"),
]

for name, statement in steps:
    print(f"importing {name}...", flush=True)
    exec(statement, globals())
    print(f"imported {name}", flush=True)

print("ALL IMPORTS OK", flush=True)
