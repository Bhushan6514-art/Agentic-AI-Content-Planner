from datetime import datetime, timedelta

def create_calendar(ideas, posts_per_week, weeks, start_date):
    total_posts = posts_per_week * weeks
    calendar = []

    dates = []
    for i in range(total_posts):
        week = i // posts_per_week
        day_offset = i % posts_per_week
        pub_date = start_date + timedelta(weeks=week, days=day_offset)
        dates.append(pub_date.strftime("%Y-%m-%d"))

    for i in range(total_posts):
        idea = ideas[i % len(ideas)]
        calendar.append({
            "title": idea["title"],
            "publish_date": dates[i],
            "format": idea.get("format", "blog"),
            "brief": idea["brief"]
        })

    return calendar
