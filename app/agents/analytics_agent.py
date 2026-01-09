# app/agents/analytics_agent.py
import json
import re
from app.utils.llm import call_llm

SYSTEM = """
You are a content analytics engine.
Evaluate content ideas for relevance, engagement, SERP difficulty and trends,
and return a JSON array. Do NOT include any explanations or markdown.
"""

REFORMAT_SYSTEM = """
You are a JSON formatter. The user gave you some text. Extract the JSON content
or convert the text into a VALID JSON array according to the requested schema,
and return ONLY the JSON. If multiple items are present, return them as an array.
"""

def _clean_text(text: str) -> str:
    if not text:
        return ""
    # remove common markdown fences
    text = re.sub(r"```(?:json|[a-zA-Z]*)", "", text)
    text = text.replace("```", "")
    return text.strip()

def _extract_json_block(text: str):
    """
    Try to find a JSON array or object inside the text.
    Prefer array; fall back to object(s).
    """
    # Greedy first array match
    arr_match = re.search(r"\[\s*[\s\S]*\]", text)
    if arr_match:
        return arr_match.group(0)

    # If no array, try to grab multiple objects and wrap in array
    objs = re.findall(r"\{(?:[^{}]*|\{[^{}]*\})*\}", text)
    if objs:
        return "[" + ",".join(objs) + "]"

    return None

def _safe_load_json(text: str):
    try:
        return json.loads(text)
    except Exception:
        return None

def analyze_topics(biz, ideas, max_tokens=700):
    """
    Returns parsed JSON array of analytics enrichment for each idea,
    or {'error': ..., 'raw': raw_text} on failure.
    """
    prompt = f"""
Business:
Name: {biz['name']}
Industry: {biz['industry']}
Audience: {biz['audience']}
Goal: {biz['goal']}

Evaluate each content idea (JSON input below) and for every idea return:
- title
- engagement_score (float 0-10)
- priority_color ("Red","Yellow","Green")
- serp_difficulty ("Low","Medium","High")
- trend_strength ("Weak","Moderate","Strong")
- monthly_prediction (one-sentence)

Input ideas:
{json.dumps(ideas, indent=2)}

Return a JSON array only.
"""
    # Try to force JSON output from the LLM
    raw = call_llm(SYSTEM, prompt, max_tokens=max_tokens, force_json=True)

    cleaned = _clean_text(raw)
    block = _extract_json_block(cleaned)

    if block:
        parsed = _safe_load_json(block)
        if parsed is not None:
            return parsed

    # If extraction failed, attempt to ask the model to reformat the raw output as JSON
    # (use a formatter system prompt and include the raw output)
    reformat_prompt = f"""
The user asked you to produce a JSON array with analytics for each idea.
The LLM output below could not be parsed as JSON. Please extract or convert it
into a VALID JSON array that matches the schema described earlier.
Here is the RAW OUTPUT:
---
{raw}
---
Return ONLY the JSON array.
"""
    reformatted = call_llm(REFORMAT_SYSTEM, reformat_prompt, max_tokens=600, force_json=True)
    reformatted_clean = _clean_text(reformatted)
    block2 = _extract_json_block(reformatted_clean)

    if block2:
        parsed2 = _safe_load_json(block2)
        if parsed2 is not None:
            return parsed2

    # Final fallback: return helpful error object with raw contents for UI debugging
    return {
        "error": "Analytics agent JSON failed after retries",
        "raw": raw,
        "reformat_attempt": reformatted
    }
