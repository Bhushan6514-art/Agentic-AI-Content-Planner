
from datetime import datetime, timedelta
from app.agents.funnel_classifier import classify_funnel

def create_calendar(ideas, biz, posts_per_week, weeks, start_date):
    # Step 1 — Classify content by funnel stage
    enriched = []
    for idea in ideas:
        stage = classify_funnel(idea["title"], idea["brief"])
        enriched.append({**idea, "stage": stage})

    # Step 2 — Sort based on business goal
    goal = biz["goal"].lower()

    if "booking" in goal or "sales" in goal or "conversion" in goal:
        # BOFU → MOFU → TOFU
        enriched.sort(key=lambda x: {"BOFU":1, "MOFU":2, "TOFU":3}[x["stage"]])
    elif "awareness" in goal or "traffic" in goal:
        # TOFU → MOFU → BOFU
        enriched.sort(key=lambda x: {"TOFU":1, "MOFU":2, "BOFU":3}[x["stage"]])
    elif "engagement" in goal:
        # Mix in a TOFU-heavy sequence
        enriched.sort(key=lambda x: {"TOFU":1, "MOFU":2, "BOFU":3}[x["stage"]])
    else:
        # Default balanced strategy
        enriched.sort(key=lambda x: {"TOFU":1, "MOFU":2, "BOFU":3}[x["stage"]])

    # Step 3 — Generate dates
    total_posts = posts_per_week * weeks
    calendar = []

    for i in range(total_posts):
        week = i // posts_per_week
        day_offset = i % posts_per_week

        pub_date = start_date + timedelta(weeks=week, days=day_offset)

        idea = enriched[i % len(enriched)]
        calendar.append({
            "title": idea["title"],
            "publish_date": pub_date.strftime("%Y-%m-%d"),
            "format": idea.get("format", "blog"),
            "brief": idea["brief"],
            "stage": idea["stage"]
        })

    return calendar
