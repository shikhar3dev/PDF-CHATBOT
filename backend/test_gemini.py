import os
from dotenv import load_dotenv
import sys

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))
key = os.environ.get('GEMINI_API_KEY')
model = os.environ.get('GEMINI_MODEL', 'gemini-1.5-flash')
print(f'Using GEMINI_API_KEY: {key}')
print(f'Using GEMINI_MODEL: {model}')
if not key:
    print('No Gemini key found')
    sys.exit(1)

# Try importing Google Generative AI
try:
    import google.generativeai as genai  # type: ignore
    print('✓ google.generativeai module is available')
except ImportError as e:
    print(f'✗ google.generativeai not installed: {e}')
    sys.exit(1)

# Configure and test the API
try:
    genai.configure(api_key=key)
    test_model = genai.GenerativeModel(model)
    response = test_model.generate_content('Say "Hello from Gemini"')
    print('✓ Gemini API is working!')
    print(f'Response: {response.text}')
except Exception as e:
    print(f'✗ Gemini API test failed: {type(e).__name__}: {e}')
