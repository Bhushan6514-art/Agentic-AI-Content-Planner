
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from datetime import datetime

from app.agents.discovery_agent import run_discovery
from app.agents.seo_agent import generate_seo_ideas
from app.agents.calendar_agent import create_calendar
from app.agents.voice_agent import rewrite_voice
from app.agents.competitor_agent import competitor_benchmark
from app.agents.analytics_agent import analyze_topics

import json

st.set_page_config(page_title="Agentic Content Planner", layout="wide")

st.title("⚡ Agentic Content Planner")
st.write("This demo uses micro-agents to create an intelligent content strategy.")

# --- SIDEBAR ---
with st.sidebar:
    st.header("Business Inputs")

    name = st.text_input("Business Name", "SkillBoost Academy")
    industry = st.text_input("Industry", "Online Courses")
    audience = st.text_input("Audience", "Students & professionals")
    goal = st.text_input("Primary Goal", "Increase enrollments")
    tone = st.selectbox("Brand Tone", ["Friendly", "Professional", "Trustworthy", "Expert"])

    posts_per_week = st.number_input("Posts per week", 1, 7, 2)
    weeks = st.number_input("Weeks to plan", 1, 12, 4)
    start_date = st.date_input("Start Date", datetime.today())

    run_button = st.button("Generate Plan")


# -------- RUN PIPELINE --------
if run_button:

    biz = {
        "name": name,
        "industry": industry,
        "audience": audience,
        "goal": goal,
        "tone": tone
    }

    # ------------------------------
    # 🔍 1. DISCOVERY AGENT
    # ------------------------------
    st.subheader("🔍 Discovery Agent Output")
    discovery_raw = run_discovery(biz)

    try:
        discovery = json.loads(discovery_raw)
    except:
        st.error("❌ Discovery agent did not return valid JSON.")
        st.code(discovery_raw)
        st.stop()

    st.json(discovery)

    pillars = discovery["pillars"]

    # ------------------------------
    # 💡 2. SEO IDEAS (using real pillars)
    # ------------------------------
    st.subheader("💡 SEO Content Ideas")

    ideas = generate_seo_ideas(biz, pillars, n=posts_per_week * weeks)

    if isinstance(ideas, dict) and "error" in ideas:
        st.error("❌ Failed to generate SEO ideas. Model did not return valid JSON.")
        st.code(ideas.get("raw", ideas))
        st.stop()

    st.json(ideas)

    # ------------------------------
    # 📅 3. CONTENT CALENDAR (goal-driven)
    # ------------------------------
    st.subheader("📅 Content Calendar")

    calendar = create_calendar(
        ideas=ideas,
        biz=biz,
        posts_per_week=posts_per_week,
        weeks=weeks,
        start_date=datetime.combine(start_date, datetime.min.time())
    )

    st.table(calendar)

    # ------------------------------
    # ✍️ 4. BRAND VOICE REWRITE (improved)
    # ------------------------------
    st.subheader("✍️ Brand Voice Rewrite Example")

    example = ideas[0]["brief"]
    rewritten = rewrite_voice(
        text=example,
        tone=tone,
        industry=industry,
        platform="Blog"
    )

    st.write("**Original:**", example)
    st.write("**Rewritten:**", rewritten)
    
    # ------------------------------
    # 📊 3. ANALYTICS LAYER
    # ------------------------------
    st.subheader("📊 Analytics Layer")
    
    analytics = analyze_topics(biz, ideas)
    
    if isinstance(analytics, dict) and "error" in analytics:
        st.error("❌ Analytics agent failed to return valid JSON")
        st.code(analytics["raw"])
        st.stop()
    
    st.json(analytics)
    
    # --- COMPETITOR BENCHMARK ---
    st.subheader("📊 Competitor Benchmark")
    
    benchmark_raw = competitor_benchmark(biz)
    
    try:
        benchmark = json.loads(benchmark_raw)
        st.json(benchmark)
    except:
        st.error("❌ Benchmark agent returned invalid JSON.")
        st.code(benchmark_raw)

    st.success("🎉 Your agentic content pipeline ran successfully!")
