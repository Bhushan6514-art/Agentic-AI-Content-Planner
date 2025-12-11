import json
import re
from app.utils.llm import call_llm

SYSTEM = "You are an SEO strategist. ALWAYS return pure JSON."

def generate_seo_ideas(biz, pillars, n=8):
    prompt = f"""
    Generate {n} SEO content ideas.
    Each item include:
    - title
    - brief
    - keywords
    - format

    Return ONLY JSON. No explanation.
    """

    raw = call_llm(SYSTEM, prompt, max_tokens=1500)

    # 1. Remove Markdown fencing like ```json or ```
    clean = re.sub(r"```[a-zA-Z]*", "", raw).replace("```", "").strip()

    # 2. Extract only the JSON array using regex
    match = re.search(r"\[.*\]", clean, re.DOTALL)
    if not match:
        return {"error": "Could not find JSON array", "raw": raw}

    json_block = match.group(0)

    # 3. Parse JSON safely
    try:
        return json.loads(json_block)
    except Exception as e:
        return {"error": f"JSON decode error: {e}", "raw": raw}
