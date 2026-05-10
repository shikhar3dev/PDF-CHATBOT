import os
from dotenv import load_dotenv
import requests

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))
key = os.environ.get('OPENAI_API_KEY')
print('Using OPENAI_API_KEY:', key)
if not key:
    print('No key found; abort')
else:
    resp = requests.get('https://api.openai.com/v1/models', headers={'Authorization': f'Bearer {key}'}, timeout=15)
    print('HTTP', resp.status_code)
    try:
        print(resp.json())
    except Exception:
        print(resp.text)
