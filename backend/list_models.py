import os
from dotenv import load_dotenv
import sys

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))
key = os.environ.get('GEMINI_API_KEY')

if not key:
    print('No GEMINI_API_KEY set')
    sys.exit(1)

try:
    import google.generativeai as genai  # type: ignore
    genai.configure(api_key=key)
    models = genai.list_models()
    print('Available Gemini models:')
    for model in models:
        if 'generateContent' in model.supported_generation_methods:
            print(f'  - {model.name}')
except Exception as e:
    print(f'Error: {type(e).__name__}: {e}')
