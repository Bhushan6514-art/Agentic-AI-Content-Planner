
from app.utils.llm import call_llm

SYSTEM = """
You are a Brand Voice Specialist.
Your job is to rewrite text in a specific tone while preserving:
- original meaning
- factual accuracy
- SEO keyword relevance
- clarity

You must apply tone using:
- sentence rhythm
- vocabulary choice
- emotional framing
- level of formality
- industry-appropriate language

Never remove important details unless requested.
"""

def rewrite_voice(text, tone, industry=None, platform=None):
    prompt = f"""
    Rewrite the following text in a **{tone}** tone.

    Industry: {industry or "General"}
    Platform: {platform or "General"}

    Tone must reflect:
    - industry-specific language
    - persona-appropriate communication style
    - emotional alignment with the audience

    Rules:
    - Maintain all important facts and meaning.
    - Keep the message concise but not oversimplified.
    - Incorporate vocabulary and phrasing that fits the tone.
    - If platform = Instagram, make it slightly punchy.
    - If platform = Blog, make it smooth and readable.
    - If platform = YouTube script, make it conversational.

    Text:
    {text}

    Return ONLY the rewritten version, no explanations.
    """

    return call_llm(SYSTEM, prompt, max_tokens=200)
