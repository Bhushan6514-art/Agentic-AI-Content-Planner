
from app.utils.llm import call_llm

SYSTEM = """
You are a senior marketing strategist specializing in niche-specific content planning.
Your job is to deeply understand the business and extract insights that are unique
to the industry, audience, and growth goal.
"""

def run_discovery(biz):
    prompt = f"""
    Analyze the following business and produce:
    
    1) **Business Summary (3 bullets)**  
       - Focus on what makes THIS business unique.  
       - Include the core offer, audience pain point, and market angle.

    2) **Industry-Specific Content Pillars (exactly 3)**  
       DO NOT produce generic pillars like "SEO", "Ultimate Guide", "Top 10".  
       Instead, produce content pillars based on the industry's natural content ecosystem:

       Rules:
       - Fitness/Nutrition → Supplements, training science, meal plans, expert insights  
       - Home Cleaning → eco-chemistry, cleaning workflows, convenience services  
       - SaaS → onboarding, retention, automation, user journeys  
       - Beauty/Skincare → skin concerns, product science, transformations  
       - Food → recipes, sourcing, health benefits  
       - Real Estate → market trends, buying guidance, property insights  
       - Automotive → detailing, maintenance, performance upgrades  
       - Education/Coaching → learning frameworks, student success, misconceptions  
       - Pet Services → grooming, health tips, owner guides

       Pillars should reflect:
       - The business model  
       - The audience’s needs  
       - The goal (bookings, sales, awareness)

    Business Data:
    Name: {biz['name']}
    Industry: {biz['industry']}
    Audience: {biz['audience']}
    Primary goal: {biz['goal']}
    Tone: {biz['tone']}

    Return the result in JSON:
    {{
       "summary": ["...", "...", "..."],
       "pillars": ["...", "...", "..."]
    }}
    """

    return call_llm(SYSTEM, prompt, max_tokens=350)
