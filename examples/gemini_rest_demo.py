import os
import httpx
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env", override=True)

key = os.getenv("GEMINI_API_KEY", "").strip()
model = os.getenv("GEMINI_MODEL", "").strip()

if not key or not model:
    raise ValueError("Missing API key or model")

model = model.removeprefix("models/")

url = (
    "https://generativelanguage.googleapis.com"
    f"/v1beta/models/{model}:generateContent"
)

headers = {
    "x-goog-api-key": key,
    "Content-Type": "application/json"
}

payload = {
    "contents": [
        {
            "parts": [
                {"text": "Explain RAG in two sentences."}
            ]
        }
    ]
}

try:
    response = httpx.post(
        url,
        headers=headers,
        json=payload,
        timeout=30,
        trust_env=False
    )

    print("Status:", response.status_code)

    if response.is_success:
        data = response.json()
        print(data["candidates"][0]["content"]["parts"][0]["text"])
    else:
        print(response.text)

except httpx.RequestError as error:
    print("Network error:", type(error).__name__)
    print(str(error))
