from app.utils.llm import call_llm

SYSTEM = "Rewrite the text in the requested brand tone. Keep it short."

def rewrite_voice(text, tone):
    prompt = f"Rewrite this in a {tone} tone:\n\n{text}"
    return call_llm(SYSTEM, prompt, max_tokens=120)
