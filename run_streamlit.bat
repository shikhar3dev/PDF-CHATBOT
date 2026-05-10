@echo off
cd /d "c:\PDF Chatbot"
call .\backend\.venv\Scripts\activate.bat
pip install -r requirements.txt --upgrade
streamlit run app.py
pause
