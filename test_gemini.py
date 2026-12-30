"""Optional live smoke test. Importing this module makes no API calls."""
import os

from google import genai


def main():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise SystemExit("Set GEMINI_API_KEY before running this live test.")
    try:
        with genai.Client(api_key=key) as client:
            response = client.models.generate_content(
                model=os.getenv("GEMINI_MODEL", "models/gemini-2.5-flash"),
                contents="Say hello",
            )
            print(response.text)
    except Exception:
        raise SystemExit("Request failed. Check your key, model and quota.") from None


if __name__ == "__main__":
    main()
