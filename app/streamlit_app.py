import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from datetime import datetime

from app.agents.discovery_agent import run_discovery
from app.agents.seo_agent import generate_seo_ideas
from app.agents.calendar_agent import create_calendar
from app.agents.voice_agent import rewrite_voice

st.set_page_config(page_title="Ar", layout="wide")

st.title("🤖 Agner (Fast Lightweight Version)")
st.write("This demo uses micro-agents to create a content plan efficiently.")

# --- SIDEBAR ---
with st.sidebar:
    st.header("Business Inputs")

    name = st.text_input("Business Name", "GreenLeaf Home Cleaning")
    industry = st.text_input("Industry", "Home Cleaning")
    audience = st.text_input("Audience", "Homeowners, professionals")
    goal = st.text_input("Primary Goal", "Increase bookings and Google reviews")
    tone = st.selectbox("Brand Tone", ["Friendly", "Professional", "Trustworthy"])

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

    st.subheader("🔍 Discovery Agent")
    discovery = run_discovery(biz)
    st.write(discovery)

    # Extract pillars (simple parsing)
    pillars = "Top 3 pillars from discovery."

    st.subheader("💡 SEO Content Ideas")
    ideas = generate_seo_ideas(biz, pillars, n=posts_per_week * weeks)

    # Handle JSON failure
    if isinstance(ideas, dict) and "error" in ideas:
        st.error("❌ Failed to generate SEO ideas. Model did not return valid JSON.")
        st.write("Raw output:")
        st.code(ideas["raw"])
        st.stop()
    
    # ensure it's a list
    if not isinstance(ideas, list):
        st.error("❌ SEO ideas returned invalid format.")
        st.write(ideas)
        st.stop()
    
    st.json(ideas)
    
    
    st.subheader("📅 Content Calendar")
    calendar = create_calendar(ideas, posts_per_week, weeks, datetime.combine(start_date, datetime.min.time()))
    st.table(calendar)

    st.subheader("✍️ Brand Voice Rewrite Example")
    example = ideas[0]["brief"]
    rewritten = rewrite_voice(example, tone)
    st.write("**Original:**", example)
    st.write("**Rewritten:**", rewritten)

    st.success("Done! Your lightweight agentic pipeline ran successfully.")
