"""
FlytBase Inbound BDR Agent — Hackathon Submission
Takes one inbound lead email and runs it through 6 chained sub-agents
(Qualification -> Research -> Response -> Case Study Match -> Partner Rec -> AE Handoff).

Each stage = one Gemini call with its own system prompt (a "sub-agent"),
consuming the previous stages' structured output. This is the delegation
model shown in the mind map.
"""

import os
import json
import time
import streamlit as st
import google.generativeai as genai
from research_data import SQM_RESEARCH, CASE_STUDY_POOL, PARTNER_ECOSYSTEM_NOTE

MODEL = "gemini-flash-latest"

st.set_page_config(page_title="FlytBase Inbound BDR Agent", layout="wide")

# ---------- API key ----------
api_key = st.sidebar.text_input("Google AI API key", type="password",
                                 value=os.environ.get("GOOGLE_API_KEY", ""))
if not api_key:
    st.info("Enter your Google AI Studio API key in the sidebar to run the agent.")
    st.stop()

genai.configure(api_key=api_key)


def call_stage(system_prompt: str, user_prompt: str) -> str:
    model = genai.GenerativeModel(MODEL, system_instruction=system_prompt)
    resp = model.generate_content(user_prompt)
    return resp.text


# ---------- Lead input ----------
st.title("FlytBase Inbound BDR Agent")
st.caption("Raw inbound email in -> qualification, research, responses, case study, partner motion, AE handoff out.")

default_email = """From: Rodrigo Castillo (r.castillo@sqm.cl)
Title: Head of Operations, Northern Operations Division
Company: Sociedad Quimica y Minera de Chile (SQM), Chile
Subject: Autonomous inspection for our Atacama lithium sites
Context: Looking for drone-based inspection for 3 large-scale, 24/7 lithium extraction
sites in the Atacama Desert. Contracted crews are expensive and hazardous. Referred by
Anglo American. Internal budget conversation scheduled for Q3."""

email_text = st.text_area("Inbound lead email", value=default_email, height=180)

run = st.button("Run agent pipeline", type="primary")

if run:
    results = {}

    # ---- Stage 1: Qualification (MEDDPICC) ----
    with st.spinner("Stage 1/6 — Qualification..."):
        sys1 = (
            "You are a B2B sales qualification agent for FlytBase (enterprise physical-AI "
            "drone autonomy). Apply the MEDDPICC framework (Metrics, Economic Buyer, Decision "
            "Criteria, Decision Process, Paper Process, Identify Pain, Champion, Competition). "
            "MEDDPICC is chosen because this is an enterprise industrial deal with a named "
            "budget cycle and a referral chain -- MEDDPICC's emphasis on economic buyer and "
            "paper process fits multi-stakeholder LATAM industrial sales better than lighter "
            "frameworks like BANT. Output valid JSON with keys: framework, known (object, one "
            "key per MEDDPICC letter with what's known from the email), missing (array of "
            "strings), fit_assessment (string), priority_score (1-10 int), priority_reasoning (string)."
        )
        results["qualification"] = call_stage(sys1, f"Inbound email:\n{email_text}")
    st.subheader("Stage 1 — Qualification (MEDDPICC)")
    st.code(results["qualification"], language="json")
    time.sleep(5)
    # ---- Stage 2: Deep Account Research ----
    with st.spinner("Stage 2/6 — Account research..."):
        sys2 = (
            "You are an account research agent. You are given REAL, pre-verified public "
            "research on the lead's company (do not invent additional facts or figures beyond "
            "what's provided or clearly general industry knowledge). Synthesize it into a "
            "research brief with sections: Org Structure & Reporting Lines, Budget Signals, "
            "Recent News & Strategic Moves, Stakeholder Priorities, Positioning Recommendation. "
            "Cite the source URLs given."
        )
        results["research"] = call_stage(
            sys2, f"Lead email:\n{email_text}\n\nVerified research data:\n{SQM_RESEARCH}"
        )
    st.subheader("Stage 2 — Deep Account Research")
    st.markdown(results["research"])
    time.sleep(5)

    # ---- Stage 3: Response Generation ----
    with st.spinner("Stage 3/6 — Drafting response sequence..."):
        sys3 = (
            "You are an inbound BDR response-writing agent for FlytBase. Using the "
            "qualification gaps and research brief provided, write a sequence of 3 emails to "
            "the buyer. Each email must state WHY it's being sent at that point (progression "
            "logic), reference specific research (not generic language), and aim to close one "
            "or more of the qualification gaps. Format: Email 1 (rationale + subject + body), "
            "Email 2, Email 3."
        )
        results["responses"] = call_stage(
            sys3,
            f"Qualification:\n{results['qualification']}\n\nResearch:\n{results['research']}\n\nOriginal email:\n{email_text}",
        )
    st.subheader("Stage 3 — Response Sequence")
    st.markdown(results["responses"])
    time.sleep(5)

    # ---- Stage 4: Case Study Matching ----
    with st.spinner("Stage 4/6 — Matching case study..."):
        sys4 = (
            "You are a case-study matching agent. You are given a pool of REAL FlytBase case "
            "studies (do not invent others) and one lead. Score each case study against the "
            "lead's industry, use case, and operational context, then pick the single best "
            "match and explain the ranking logic explicitly (do not just assert the answer -- "
            "show the comparison across all candidates). Output the ranking table then the final pick."
        )
        pool_str = json.dumps(CASE_STUDY_POOL, indent=2)
        results["case_study"] = call_stage(
            sys4, f"Lead email:\n{email_text}\n\nCase study pool:\n{pool_str}"
        )
    st.subheader("Stage 4 — Case Study Match")
    st.markdown(results["case_study"])
    time.sleep(5)

    # ---- Stage 5: Partner Identification ----
    with st.spinner("Stage 5/6 — Go-to-market motion..."):
        sys5 = (
            "You are a go-to-market routing agent. Decide direct-AE vs partner-led motion for "
            "this LATAM lead, using the region/complexity signals in the lead and the partner "
            "ecosystem note provided. Justify with region, deal complexity (multi-site, "
            "budget-committee sale), and partner precedent. If partner-led, name the partner type."
        )
        results["partner"] = call_stage(
            sys5, f"Lead email:\n{email_text}\n\nPartner ecosystem note:\n{PARTNER_ECOSYSTEM_NOTE}"
        )
    st.subheader("Stage 5 — Partner / GTM Motion")
    st.markdown(results["partner"])
    time.sleep(5)

    # ---- Stage 6: AE Handoff Summary ----
    with st.spinner("Stage 6/6 — AE handoff summary..."):
        sys6 = (
            "You are writing the final AE handoff summary. Combine all prior stage outputs "
            "into a tight, scannable brief an Account Executive can act on in under 2 minutes. "
            "Sections: Buyer Context, Qualification Status, Top 3 Research Highlights, "
            "Recommended Case Study + why, Suggested Next Step + rationale."
        )
        combined = "\n\n".join(f"## {k}\n{v}" for k, v in results.items())
        results["handoff"] = call_stage(sys6, combined)
    st.subheader("Stage 6 — AE Handoff Summary")
    st.markdown(results["handoff"])

    st.success("Pipeline complete.")
    st.download_button(
        "Download full run as JSON",
        data=json.dumps(results, indent=2),
        file_name="bdr_agent_run.json",
    )