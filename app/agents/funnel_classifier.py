from app.utils.llm import call_llm

FUNNEL_SYSTEM = "You are a marketing strategist. Classify content into TOFU, MOFU, or BOFU."

def classify_funnel(title, brief):
    prompt = f"""
    Title: {title}
    Brief: {brief}

    Classify the content intent:
    - TOFU (educational, awareness)
    - MOFU (solution-oriented, comparison)
    - BOFU (decision, booking, product-focused)

    Return only one label: TOFU, MOFU, or BOFU.
    """
    return call_llm(FUNNEL_SYSTEM, prompt, max_tokens=5).strip()
