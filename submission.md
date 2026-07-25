# Submission

## What I built
A 6-stage AI agent workflow (Python + Streamlit, calling Google's Gemini 3 Flash Preview via the Google AI Studio API) that takes one raw inbound lead email and automatically produces everything a human inbound BDR would produce: a MEDDPICC qualification, a research brief, an adaptive email sequence, a matched case study, a go-to-market recommendation, and an AE handoff summary — no manual writing involved after the email is submitted.

## Architecture / Flow
```mermaid
flowchart TD
  A[Inbound email] --> B[Stage 1: MEDDPICC Qualification]
  B --> C[Stage 2: Deep Account Research]
  C --> D{Qualification gaps critical?}
  D -->|non-blocking, always continue| E[Stage 3: Response Sequence]
  E --> F[Stage 4: Case Study Matching]
  F --> G[Stage 5: Partner / GTM Motion]
  G --> H[Stage 6: AE Handoff Summary]
```

Each stage is a separate Gemini call with its own narrow system prompt (a distinct sub-agent), and only consumes the previous stage's structured output — not the raw email plus every prior stage dumped into one context. This was a deliberate choice over a single mega-prompt: it keeps each step inspectable and mirrors how a BDR team actually delegates (qualification vs. research vs. writing vs. routing are different skills).

## Why this solves the brief
- **Six stages, six sub-agents** — matches the requirement to delegate rather than dump everything on one agent.
- **Stage 1** states and justifies the chosen framework (MEDDPICC) instead of picking one silently.
- **Stage 2** is grounded in real, sourced data (SQM's actual 2025–2027 $2.7B capex program and Codelco/Nova Andino Litio joint venture, pulled from SEC filings and company announcements) rather than fabricated figures.
- **Stage 3** explicitly ties each email's rationale to a gap identified in Stage 1, giving a visible progression logic.
- **Stage 4** scores a pool of real FlytBase case studies against the lead rather than hard-coding the Anglo American match — the Anglo American connection is *discovered* through scoring, not asserted.
- **Stage 6** is a single scannable brief, written for an AE to act on immediately, as the rubric asks.

## Evidence from the codebase
- `app.py` — the 6 chained Gemini calls, one system prompt per stage
- `research_data.py` — the pre-verified public research (SQM filings, FlytBase case study pool) each stage draws on, with source URLs attached to every fact
- `mindmap.html` — the thought-process artifact showing the sub-agent delegation and decision fork

## Demo / results
*[Paste your actual live run's output here before submitting — at minimum, Stage 1's JSON output and Stage 6's final handoff summary, as proof the deployed system actually runs end-to-end.]*

Live system: *[your Streamlit Cloud URL, e.g. https://bdr-agent-xyz123.streamlit.app]*
Repo: *[your GitHub repo URL]*

## Notes and limitations
- **Research and case-study data were pre-fetched via web search ahead of the build**, not scraped live from flytbase.com or SQM's investor site at runtime. This was a deliberate tradeoff to keep the system reliable within the time box rather than depending on a live scraper working correctly during the demo. All facts are real and sourced (see `research_data.py`), but the *retrieval* step is not autonomous — only the *matching/synthesis* step is.
- Stage 4's case-study matching logic is genuinely comparative (the model scores all 4 candidates against the lead), not a hard-coded lookup — but the candidate pool itself is fixed rather than dynamically searched.
- Used Google's Gemini 3 Flash Preview instead of a paid Claude key, due to time and budget constraints during the build — same prompt/delegation logic, different model backend. The brief permits "Python...or equivalent" tooling.
- Given more time, the natural next step would be a live web-search tool call in Stage 2 and Stage 4 instead of a static research file.