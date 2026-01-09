import json
import re
from app.utils.llm import call_llm

SYSTEM = """
You are an industry-specific SEO strategist.
Your job is to generate highly relevant, high-intent SEO topics based on the
business, its content pillars, the industry, and the audience needs.

Rules:
- Topics MUST be specific to the business and industry.
- Do NOT use generic templates like “Ultimate Guide”, “Top 10 Tools”, “Common Mistakes”.
- Make ideas unique, educational, and aligned with the primary goal.
- Always return pure JSON.
"""

def generate_seo_ideas(biz, pillars, n=8):
    prompt = f"""
    Business Name: {biz['name']}
    Industry: {biz['industry']}
    Audience: {biz['audience']}
    Primary Goal: {biz['goal']}
    Tone: {biz['tone']}

    Content Pillars:
    {pillars}

    Generate {n} SEO content ideas SPECIFIC to this industry.
    
    Each item must include:
    - title: (use industry terminology, strong hooks, avoid generic titles)
    - brief: (1–2 lines explaining angle and value)
    - keywords: (long-tail SEO keywords relevant to audience intent)
    - format: (choose format relevant to niche: comparison, science breakdown, walkthrough, buyer guide, case study, routine/tutorial, checklist, etc.)

    Examples of niche-specific patterns:
    - Fitness: “Creatine Loading vs Microdosing: Which Builds More Strength?”
    - Cleaning: “How Professionals Remove Hard Water Stains in 10 Minutes”
    - SaaS: “Why 60% of Users Drop Off Before Activation (And How to Fix It)”
    - Beauty: “Retinol vs Bakuchiol: Which Works for Sensitive Skin?”
    - Real Estate: “2025 Price Forecast for 2BHKs in Pune”
    - Pet Care: “How to Reduce Shedding in Double-Coated Breeds”

    Output MUST be a JSON array only. No commentary, no Markdown.
    """

    raw = call_llm(SYSTEM, prompt, max_tokens=1600)

    clean = re.sub(r"```[a-zA-Z]*", "", raw).replace("```", "").strip()

    match = re.search(r"\[.*\]", clean, re.DOTALL)
    if not match:
        return {"error": "Could not find JSON array", "raw": raw}

    json_block = match.group(0)

    try:
        return json.loads(json_block)
    except Exception as e:
        return {"error": f"JSON decode error: {e}", "raw": raw}
