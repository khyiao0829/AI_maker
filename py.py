import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
print("API Key Prefix:", os.getenv("OPENAI_API_KEY")[:10])
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
try:
    client.models.list()
    print("✅  API Key 유효합니다!")
except Exception as e:
    print("❌  오류:", e)
PY
