
import os
import time
from functools import lru_cache
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Load both keys
DEEPSEEK_KEY = os.getenv("DEEPSEEK_API_KEY")
OPENAI_KEY   = os.getenv("OPENAI_API_KEY")

# Choose provider
if DEEPSEEK_KEY:
    client = OpenAI(
        api_key=DEEPSEEK_KEY,
        base_url="https://api.deepseek.com"
    )
    MODEL = "deepseek-chat"
    PROVIDER = "deepseek"

elif OPENAI_KEY:
    client = OpenAI(
        api_key=OPENAI_KEY,
        base_url="https://api.openai.com/v1"
    )
    MODEL = "gpt-4.1-mini"  # upgradeable
    PROVIDER = "openai"

else:
    raise Exception("❌ No API key found. Add DEEPSEEK_API_KEY or OPENAI_API_KEY")

print(f"⚡ Using LLM provider: {PROVIDER}, model: {MODEL}")


# ---------------------------------------------
# MAIN LLM CALL FUNCTION
# ---------------------------------------------
def call_llm(
    system_prompt: str,
    user_prompt: str,
    max_tokens=400,
    temperature=0.7,
    force_json=False,
    retries=2
):
    """
    Generic LLM caller for all agents.

    force_json=True → automatically ask the model to respond ONLY with JSON.
    """

    # Modify prompts when forcing structured output
    if force_json:
        system_prompt += "\nIMPORTANT: Return ONLY valid JSON. No Markdown, no comments."

    attempt = 0
    while attempt <= retries:
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user",  "content": user_prompt},
                ],
                temperature=temperature,
                max_tokens=max_tokens,
            )

            content = response.choices[0].message.content

            # DeepSeek often adds backticks. Strip automatically.
            if PROVIDER == "deepseek":
                content = content.replace("```json", "").replace("```", "").strip()

            return content

        except Exception as e:
            print(f"⚠️ LLM error (attempt {attempt+1}): {e}")
            time.sleep(0.75)
            attempt += 1

    return "LLM error: Failed after retries."
