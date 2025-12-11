from app.utils.llm import call_llm

SYSTEM = "You are an expert marketing analyst. Keep responses concise."

def run_discovery(biz):
    prompt = f"""
    Summarize this business in 3 bullet points.
    Extract exactly 3 content pillars.

    Business name: {biz['name']}
    Industry: {biz['industry']}
    Audience: {biz['audience']}
    Primary goal: {biz['goal']}
    Tone: {biz['tone']}
    """

    return call_llm(SYSTEM, prompt, max_tokens=200)
