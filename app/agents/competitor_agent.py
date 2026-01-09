from app.utils.llm import call_llm

SYSTEM = """
You are a competitor benchmarking analyst.

You DO NOT identify specific competitor names.
Instead, you estimate competitor posting frequency based on industry norms
and recommend an optimal content frequency for this business.

Always return pure JSON.
"""

def competitor_benchmark(biz):
    prompt = f"""
    Business Name: {biz['name']}
    Industry: {biz['industry']}
    Audience: {biz['audience']}
    Goal: {biz['goal']}

    Task:
    - Estimate industry-average posting frequency per week (competitors_publish)
    - Recommend a better posting frequency (recommended)
    - Provide a 1-line reason

    Output example:
    {{
      "competitors_publish": 3,
      "recommended": 4,
      "reason": "Industry brands publish around 3 times a week; posting 4 times increases visibility."
    }}
    """

    return call_llm(SYSTEM, prompt, max_tokens=150)
