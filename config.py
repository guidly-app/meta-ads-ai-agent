import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID", "")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY não encontrada no .env")

client = OpenAI(
    api_key=OPENAI_API_KEY,
    timeout=60.0,
    max_retries=1,
)