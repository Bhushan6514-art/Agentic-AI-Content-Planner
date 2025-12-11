import os
from openai import OpenAI
from functools import lru_cache
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DEEPSEEK_API_KEY")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com"
)

MODEL = "deepseek-chat"   # or deepseek-reasoner


@lru_cache(maxsize=128)
def call_llm(system_prompt: str, user_prompt: str, max_tokens=300, temperature=0.6):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt},
            ],
            max_tokens=max_tokens,
            temperature=temperature,
        )

        # DeepSeek returns an object, not dict
        return response.choices[0].message.content

    except Exception as e:
        return f"LLM error: {str(e)}"
