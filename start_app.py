#!/usr/bin/env python
"""
Streamlit startup script for PDF Chatbot
"""
import subprocess
import sys
import os

os.chdir(r"c:\PDF Chatbot")

# Run streamlit
subprocess.call([
    sys.executable, "-m", "streamlit", "run", "app.py",
    "--server.port=8501",
    "--server.headless=false"
])
