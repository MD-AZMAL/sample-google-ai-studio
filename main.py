import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

MODEL = "gemini-2.5-flash"
PROMPT = "how many r's in strawberrrrry"


def main() -> int:
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    print("API KEY = ", api_key)

    if not api_key:
        print("ERROR: GEMINI_API_KEY is missing from environment or .env")
        return 1

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=MODEL,
            contents=PROMPT,
            config=types.GenerateContentConfig(
                temperature=0,
            ),
        )
    except Exception as exc:
        print(f"ERROR calling {MODEL}:")
        print(str(exc))
        return 2

    text = (response.text or "").strip()
    if not text:
        print(f"ERROR: {MODEL} returned an empty response")
        return 3

    print(f"Model: {MODEL}")
    print(f"Prompt: {PROMPT}")
    print("Response:")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
