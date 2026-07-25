"""
Real, sourced research on SQM + FlytBase case studies.
Gathered via live web search on 2026-07-25. Every fact below has a source URL.
This is the "Stage 2 research" and "Stage 4 case study pool" the agent draws on —
the LLM still does the SYNTHESIS and MATCHING (nothing about the final
recommendation is hard-coded), only the raw facts are pre-fetched so the
30-minute build doesn't depend on live scraping working on demo day.
"""

SQM_RESEARCH = """
COMPANY: Sociedad Quimica y Minera de Chile (SQM) — NYSE: SQM
SEGMENT RELEVANT TO LEAD: Lithium & Derivatives division, Salar de Atacama operations (Northern Chile)

CAPEX / BUDGET SIGNALS (Source: SQM Form 6-K, Q3 2025 earnings release, SEC EDGAR):
- SQM has a US$2.7 billion capex program for 2025-2027, evenly distributed across
  the 3 years, ~25% allocated to maintenance capex.
- Funds the seawater pipeline, Maria Elena iodine site, and expansion of lithium
  carbonate/hydroxide capacity in Chile, plus Mt Holland and Andover projects in Australia.
- Q3 2025: lithium & derivatives revenue was $603.7M, up 21.4% YoY on record volumes.

STRATEGIC / ORGANIZATIONAL SIGNAL (Source: SQM/Codelco joint statements, Dec 2025-Feb 2026):
- SQM completed a landmark joint venture with state-owned Codelco: "Nova Andino Litio"
  (formerly SQM Salar), which will run lithium production in the Salar de Atacama
  through 2060. SQM controls operations through 2030; Codelco takes over 2031-2060.
- The JV produced 233,000 metric tons of lithium carbonate equivalent in 2025,
  above initial targets, and SQM plans to lift Atacama output ~30% in coming years.
- China's antitrust regulator (SAMR) cleared the Codelco partnership in late 2025 —
  described internally as a "major milestone."
- Lithium prices fell sharply (Salar avg $30,467/ton in 2023 -> $9,174/ton in 2025),
  meaning cost discipline and opex efficiency are under active board scrutiny —
  operational cost items like inspection/monitoring crews are a plausible target.

WHY THIS MATTERS FOR THE LEAD (Rodrigo Castillo, Head of Ops, Northern Operations):
- He sits inside the exact division (Atacama lithium ops) that is mid-expansion,
  post-JV, and under margin pressure from falling lithium prices.
- "Contracted crews are expensive and hazardous" maps directly to SQM's own
  25%-of-capex maintenance spend and the JV's cost-discipline narrative.
- A Q3 budget conversation timeline lines up with SQM's evenly-phased 2025-2027
  capex cycle — i.e. there is very likely an open budget line he can pull from now.

POSITIONING RECOMMENDATION:
Lead with opex/safety ROI (labor cost reduction, hazard elimination) rather than a
pure "innovation/technology" pitch — SQM's own investor language is currently
cost-and-execution-discipline-focused, not experimentation-focused.

SOURCES:
- https://www.sec.gov/Archives/edgar/data/909037/000090903725000042/a6-k_3q2025earningsrelease.htm
- https://investingnews.com/sqm-codelco-lithium-joint-venture/
- https://www.stocktitan.net/sec-filings/SQM/20-f-chemical-mining-co-of-chile-inc-files-annual-report-foreign-issu-6516f7b02afb.html
"""

CASE_STUDY_POOL = [
    {
        "name": "Anglo American — Quellaveco Mine, Peru",
        "industry": "Mining (copper), 24/7 hazardous site",
        "summary": (
            "Anglo American deployed FlytBase drone-in-a-box autonomy at its Quellaveco "
            "copper mine — the first fully autonomous mining drone system in Peru — in "
            "partnership with regional integrator UAV LATAM. Results: 67% reduction in "
            "inspection-related downtime, 100% elimination of human exposure to hazardous "
            "zones, 300% increase in inspection frequency/data quality, 85% reduction in "
            "inspection labor cost, 90% reduced travel time. Drones also inspect blast "
            "areas prior to detonation."
        ),
        "source": "https://www.flytbase.com/case-studies/anglo-american-autonomous-mining-drones-peru-case-study",
    },
    {
        "name": "Shell — Rotterdam, Netherlands",
        "industry": "Energy / critical infrastructure",
        "summary": "Shell uses FlytBase docked drones for critical energy infrastructure inspection; 30,000+ drone flights logged.",
        "source": "https://www.flytbase.com/case-studies",
    },
    {
        "name": "Stattnett (Norway) — power grid",
        "industry": "Energy / utilities",
        "summary": "Norwegian energy provider manages 11,000+ km of power line and 50 substations with automated scheduled drone inspections.",
        "source": "https://www.autonomyglobal.co/autonomous-drone-in-a-box-solutions-real-global-efficiencies-and-industry-insights-from-commercial-uav-expo-2025/",
    },
    {
        "name": "Aerial Fences — North America ranches",
        "industry": "Agriculture / rural security",
        "summary": "Automated ranch security and oversight; ~$35,000 estimated annual savings per ranch.",
        "source": "https://www.flytbase.com/case-studies",
    },
]

PARTNER_ECOSYSTEM_NOTE = """
LATAM go-to-market precedent (Source: FlytBase/Anglo American case study):
Anglo American's Quellaveco (Peru) deployment — the closest existing analog to this
lead, same region (LATAM), same vertical (mining/mineral extraction), same driver
(hazardous 24/7 site inspection) — was executed through regional integration partner
UAV LATAM, not a direct-only motion. UAV LATAM provided on-ground deployment and
integration expertise for the mine site.
"""
