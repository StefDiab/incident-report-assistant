# Author: Mostafa Aldiab
"""Print the model names your API key can use, so you can copy one into .env.

Run from the project folder:
    python -m backend.list_models
"""
from dotenv import load_dotenv

load_dotenv(override=True)

from . import ai_providers as ai_client  # noqa: E402

HELP = {
    400: "The key is not valid. Copy it again with 'Copy key' (the whole key, no spaces), or create a new one.",
    401: "The key is not valid. Copy it again, or create a new one.",
    403: "The key was refused – it may be deleted or restricted. Create a new key.",
    429: "Too many requests – wait a minute and try again.",
}


def main() -> None:
    p = ai_client.provider()
    print(f"Provider: {p}")
    problem = ai_client.key_problem()
    if problem:
        print(f"Problem: {problem}")
        return
    try:
        if p == "gemini":
            names = ai_client.gemini_models()
        elif p == "ollama":
            names = ai_client.ollama_models()
            if not names:
                print("No models downloaded yet. Run:  ollama pull qwen2.5:3b")
                return
        elif p == "anthropic":
            import anthropic
            names = [m.id for m in anthropic.Anthropic(api_key=ai_client.api_key()).models.list().data]
        else:
            from openai import OpenAI
            client = OpenAI(api_key=ai_client.api_key(), base_url=ai_client.PROVIDERS[p]["base_url"])
            names = sorted(m.id for m in client.models.list().data)
    except Exception as e:  # show a short, readable message instead of a long traceback
        text = str(e)
        code = next((c for c in HELP if str(c) in text[:40]), None)
        print(f"Error: {text[:200]}")
        if code:
            print(f"What to do: {HELP[code]}")
        return
    for n in names:
        print("  ", n)
    tip = "  (pick one with 'flash' or 'lite' for the free tier)" if p == "gemini" else ""
    print(f"\nCopy one name into .env as {ai_client.PROVIDERS[p]['model_env']}=...{tip}")


if __name__ == "__main__":
    main()
