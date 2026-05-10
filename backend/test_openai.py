from dotenv import load_dotenv
import os
import openai

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))
key = os.environ.get('OPENAI_API_KEY')
print('OPENAI_API_KEY (from env):', key)
if not key:
    print('No OPENAI_API_KEY set; skipping API test.')
else:
    openai.api_key = key
    try:
        models = openai.Model.list()
        print('OpenAI API reachable, models count:', len(models.data))
    except Exception as e:
        print('OpenAI API test failed:', type(e).__name__, e)
