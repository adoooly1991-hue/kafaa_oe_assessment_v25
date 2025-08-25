
import streamlit as st, yaml, os, pandas as pd

st.set_page_config(page_title="Kafaa OE Assessment — v25.1", layout="wide")
st.sidebar.title("Kafaa OE Assessment")
st.sidebar.caption("v25.1 • NOW + NEXT UI")

# Brand & Tour
CARD_CSS = """
<style>
:root { --k-primary: #C00000; --k-muted:#f7f7f9; }
.block-container { padding-top: 1.2rem; }
.k-card { background: white; border-radius: 14px; padding: 14px 16px; box-shadow: 0 2px 10px rgba(0,0,0,0.06); border: 1px solid #eee; }
.k-muted { background: var(--k-muted); border-radius: 12px; padding:10px 12px; }
.k-badge { display:inline-block; background:#fdeaea; color:#7a0d0d; padding:2px 8px; border-radius:999px; font-size:12px; margin-left:6px; }
hr { border-top: 1px solid #eee; }
</style>
"""
st.markdown(CARD_CSS, unsafe_allow_html=True)

with st.sidebar.expander("✨ Tour & Glossary"):
    st.toggle("Tour mode (show explanations)", value=True, key="tour_mode")
    st.write("**Glossary** — Takt: Available time / Demand. CT: Cycle time per unit. WIP: Work‑in‑process.")

# Profile
templates = yaml.safe_load(open("templates.yaml","r",encoding="utf-8"))
profiles = templates.get("profiles",{})
names = {k:v["label"] for k,v in profiles.items()}
profile_key = st.sidebar.selectbox("Industry profile", options=list(names.keys()), format_func=lambda k: names[k], index=0)
st.session_state["profile_key"] = profile_key

st.title("🏁 Welcome")
st.write("Use the sidebar pages to navigate. Start with **01b — Guided Questionnaire** and **02 — Product & Financials**.")

# Quick CT/takt capture (for dashboard)
with st.expander("Quick CT/Takt setup"):
    col1,col2 = st.columns(2)
    with col1:
        st.session_state["avail_sec"] = st.number_input("Available time per shift (sec)", value=28800, step=600)
        st.session_state["demand_units"] = st.number_input("Demand per shift (units)", value=100, step=10)
        st.session_state["takt_sec"] = st.session_state["avail_sec"]/max(st.session_state["demand_units"],1)
    with col2:
        st.write("CT table (step & CT) — add rows in VSM page.")
        st.session_state.setdefault("ct_table", [])
st.success("Ready. Jump to **03a — Executive Dashboard** anytime.")
st.sidebar.divider(); st.sidebar.caption("Powered by Kafaa • v25.1")
