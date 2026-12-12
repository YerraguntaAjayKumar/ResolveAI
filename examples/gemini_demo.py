import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Locate project root directory
ROOT = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(ROOT / ".env", override=True)

api_key = os.getenv("GEMINI_API_KEY", "").strip()
model = os.getenv("GEMINI_MODEL", "").strip()

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing in .env")

if not model:
    raise ValueError("GEMINI_MODEL is missing in .env")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model=model,
    contents="Explain RAG in two simple sentences."
)

print(response.text)
