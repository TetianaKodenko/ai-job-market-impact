import html
import os
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="AI Exposure Overview — IT Careers",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# 1. DATA LOADING
# -----------------------------------------------------------------------------
CLEAN_DIR = os.path.join("data", "clean")


@st.cache_data
def load_data():
    occ = pd.read_csv(os.path.join(CLEAN_DIR, "master_occupations.csv"))
    tasks = pd.read_csv(os.path.join(CLEAN_DIR, "master_tasks.csv"))
    skills = pd.read_csv(os.path.join(CLEAN_DIR, "master_skills.csv"))
    return occ, tasks, skills


occ_df, tasks_df, skills_df = load_data()

# -----------------------------------------------------------------------------
# 2. CUSTOM CSS (DARK BENTO + BAR GRADIENTS + TOOLTIPS + FOOTER NOTE)
# -----------------------------------------------------------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Hide default Streamlit chrome */
#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2.5rem !important;
    max-width: 1480px;
}

/* Page canvas */
.stApp {
    background: radial-gradient(circle at 12% 10%, #131B36 0%, #080B14 48%, #06080F 100%);
    color: #F8FAFC;
}

/* Header typography */
.hero-title {
    font-size: 2.05rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    background: linear-gradient(90deg, #FFFFFF 0%, #CBD5E1 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    line-height: 1.15;
}
.hero-sub {
    color: #94A3B8;
    font-size: 0.95rem;
    margin-top: 0.25rem;
    margin-bottom: 1.1rem;
}

/* Styled Bento containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15, 21, 38, 0.78);
    border: 1px solid rgba(148, 163, 184, 0.14) !important;
    border-radius: 18px !important;
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45);
    backdrop-filter: blur(12px);
}

/* Scrollable left occupations box and sticky right detail drawer */
div[data-testid="stHorizontalBlock"] > div[data-testid="column"]:first-child div[data-testid="stVerticalBlockBorderWrapper"] {
    max-height: 70vh;
    overflow-y: auto;
}
div[data-testid="stHorizontalBlock"] > div[data-testid="column"]:nth-child(2) {
    position: sticky;
    top: 1rem;
    align-self: flex-start;
    max-height: 85vh;
    overflow-y: auto;
}

/* Search input */
div[data-baseweb="input"] > div {
    background-color: rgba(15, 23, 42, 0.85) !important;
    border: 1px solid rgba(148, 163, 184, 0.2) !important;
    border-radius: 999px !important;
    color: #F8FAFC !important;
}

/* Top gradient legend matching bar fills */
.legend-bar-box {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 14px;
    padding-top: 6px;
    font-size: 0.8rem;
    color: #CBD5E1;
    flex-wrap: wrap;
}
.legend-item {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-weight: 600;
}
.legend-swatch {
    display: inline-block;
    width: 24px;
    height: 8px;
    border-radius: 999px;
}

/* Row alignment & gradient bars */
.role-label {
    font-size: 0.92rem;
    font-weight: 600;
    color: #E2E8F0;
    line-height: 1.3;
    padding-top: 4px;
}
.role-label-active {
    color: #38BDF8;
    font-weight: 700;
}
.bar-track {
    width: 100%;
    height: 12px;
    background: rgba(30, 41, 59, 0.75);
    border-radius: 999px;
    overflow: hidden;
    margin-top: 8px;
    border: 1px solid rgba(255, 255, 255, 0.05);
}
/* High: Cyan to Green */
.bar-fill-high {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #06B6D4 0%, #10B981 55%, #34D399 100%);
    box-shadow: 0 0 12px rgba(16, 185, 129, 0.45);
}
/* Medium: Yellow to Orange */
.bar-fill-medium {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #FACC15 0%, #F59E0B 55%, #EA580C 100%);
    box-shadow: 0 0 12px rgba(245, 158, 11, 0.42);
}
/* Low: Red to Magenta */
.bar-fill-low {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #EF4444 0%, #EC4899 55%, #D946EF 100%);
    box-shadow: 0 0 12px rgba(236, 72, 153, 0.45);
}

/* Table column headers */
.col-header {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94A3B8;
    padding-bottom: 2px;
}

/* Metric pills */
.metric-pill {
    display: inline-block;
    padding: 3px 9px;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 700;
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid rgba(148, 163, 184, 0.24);
    color: #E2E8F0;
    text-align: center;
    white-space: nowrap;
}
.score-hover {
    cursor: help;
}
.pill-high { border-color: rgba(16, 185, 129, 0.55); color: #34D399; }
.pill-medium { border-color: rgba(245, 158, 11, 0.55); color: #FBBF24; }
.pill-low { border-color: rgba(244, 63, 94, 0.55); color: #FB7185; }

/* Compact Explore & Close buttons */
div.stButton > button {
    border-radius: 999px !important;
    padding: 0.18rem 0.65rem !important;
    font-size: 0.75rem !important;
    font-weight: 600 !important;
    background: rgba(30, 41, 59, 0.85) !important;
    border: 1px solid rgba(148, 163, 184, 0.25) !important;
    color: #E2E8F0 !important;
    white-space: nowrap !important;
    transition: all 0.15s ease;
}
div.stButton > button:hover {
    border-color: #38BDF8 !important;
    color: #FFFFFF !important;
    box-shadow: 0 0 12px rgba(56, 189, 248, 0.35);
}

/* Drawer panel styling */
.drawer-header {
    font-size: 1.45rem;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 1.25;
    margin-top: 0.35rem;
    margin-bottom: 0.5rem;
}
.drawer-desc {
    font-size: 0.86rem;
    color: #CBD5E1;
    line-height: 1.5;
    background: rgba(15, 23, 42, 0.65);
    padding: 0.75rem 0.9rem;
    border-radius: 12px;
    border-left: 3px solid #38BDF8;
    margin: 0.75rem 0 1rem 0;
}
.kpi-strip {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.55rem;
    margin-bottom: 1rem;
}
.kpi-box {
    background: rgba(15, 23, 42, 0.8);
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 12px;
    padding: 0.6rem 0.7rem;
    text-align: center;
}
.kpi-label {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #94A3B8;
}
.kpi-val {
    font-size: 1.02rem;
    font-weight: 800;
    color: #F8FAFC;
    margin-top: 2px;
}

/* Skill badges */
.skill-wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    margin-top: 0.5rem;
}
.skill-chip {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 11px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    background: rgba(15, 23, 42, 0.9);
    cursor: help;
}
.chip-high { border: 1px solid rgba(16, 185, 129, 0.6); color: #6EE7B7; }
.chip-medium { border: 1px solid rgba(245, 158, 11, 0.6); color: #FCD34D; }
.chip-low { border: 1px solid rgba(244, 63, 94, 0.6); color: #FDA4AF; }
.chip-score {
    font-size: 0.7rem;
    opacity: 0.85;
    padding-left: 4px;
    border-left: 1px solid rgba(255, 255, 255, 0.15);
}

/* Task items */
.task-item {
    font-size: 0.84rem;
    color: #E2E8F0;
    padding: 0.45rem 0.65rem;
    margin-bottom: 0.4rem;
    border-radius: 9px;
    background: rgba(15, 23, 42, 0.65);
    line-height: 1.4;
}
.task-auto { border-left: 3px solid #F43F5E; }
.task-human { border-left: 3px solid #10B981; }

/* Study project methodology & limitations note */
.study-note {
    margin-top: 1.25rem;
    padding: 0.85rem 1.15rem;
    background: rgba(15, 21, 38, 0.62);
    border: 1px solid rgba(148, 163, 184, 0.14);
    border-radius: 14px;
    font-size: 0.79rem;
    color: #94A3B8;
    line-height: 1.55;
}
.study-note strong {
    color: #CBD5E1;
}
</style>
""",
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# 3. SESSION STATE & HELPER FUNCTIONS
# -----------------------------------------------------------------------------
if "selected_soc" not in st.session_state:
    st.session_state.selected_soc = None


@st.cache_data
def build_role_justifications(occ: pd.DataFrame, tasks: pd.DataFrame, skills: pd.DataFrame) -> dict:
    """Builds AI resilience score justifications using high-importance core skills (excluding low-relevance physical work context)."""
    justifications = {}
    reason_cols = [c for c in occ.columns if any(k in c.lower() for k in ("reason", "justif", "explanation", "summary"))]

    for _, r in occ.iterrows():
        soc = str(r["O*NET-SOC Code"])
        score = int(round(float(r["AI Resilience Score"]))) if pd.notna(r["AI Resilience Score"]) else 50
        tier = str(r["Resilience Tier"]) if pd.notna(r["Resilience Tier"]) else "Medium"

        explicit_reason = ""
        for col in reason_cols:
            if pd.notna(r[col]) and str(r[col]).strip():
                explicit_reason = str(r[col]).strip()
                break

        if explicit_reason:
            justifications[soc] = f"AI Resilience: {score}/100 ({tier}) — {explicit_reason}"
            continue

        r_tasks = tasks[tasks["O*NET-SOC Code"] == soc].drop_duplicates(subset=["Task"])
        n_auto = int((r_tasks["AI Task Group"] == "AI-Automated").sum())
        n_human = int((r_tasks["AI Task Group"] == "Human-Led").sum())

        # Filter to core cognitive/domain categories first, take top 8 by importance (Data Value),
        # and pick the highest-resilience skills among those core role competencies.
        core_skills = skills[
            (skills["O*NET-SOC Code"] == soc)
            & (skills["Category"].isin(["skill", "knowledge", "software skill"]))
        ].copy()

        top_important = core_skills.sort_values(by="Data Value", ascending=False, na_position="last").head(8)
        top_resilient = (
            top_important.sort_values(by=["Skill Resilience", "Data Value"], ascending=[False, False], na_position="last")[
                "Element Name"
            ]
            .dropna()
            .unique()
            .tolist()[:2]
        )
        top_str = ", ".join(top_resilient) if top_resilient else "domain judgment"

        if tier == "High":
            summary = f"{n_human} human-led vs {n_auto} AI-automated tasks; anchored by {top_str}."
        elif tier == "Medium":
            summary = f"Balanced exposure ({n_auto} AI-automated, {n_human} human-led tasks); relies on {top_str}."
        else:
            summary = f"Higher routine exposure ({n_auto} AI-automated vs {n_human} human-led tasks); core anchor: {top_str}."

        justifications[soc] = f"AI Resilience: {score}/100 ({tier}) — {summary}"

    return justifications


role_justifications = build_role_justifications(occ_df, tasks_df, skills_df)


def render_ring_gauge(score: float, tier: str) -> str:
    """Renders an inline SVG gradient ring gauge matching the Bento drawer."""
    pct = max(0.0, min(100.0, float(score)))
    radius = 46
    circumference = 2 * 3.14159 * radius
    offset = circumference * (1 - pct / 100.0)

    if tier == "High":
        c1, c2 = "#06B6D4", "#10B981"
    elif tier == "Medium":
        c1, c2 = "#FACC15", "#EA580C"
    else:
        c1, c2 = "#EF4444", "#D946EF"

    return f"""
    <div style="display:flex; justify-content:center; margin: 0.4rem 0 0.6rem 0;">
      <svg width="132" height="132" viewBox="0 0 120 120">
        <defs>
          <linearGradient id="ringGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="{c1}" />
            <stop offset="100%" stop-color="{c2}" />
          </linearGradient>
        </defs>
        <circle cx="60" cy="60" r="{radius}" fill="none" stroke="rgba(148,163,184,0.16)" stroke-width="10" />
        <circle cx="60" cy="60" r="{radius}" fill="none" stroke="url(#ringGrad)" stroke-width="10"
                stroke-linecap="round" stroke-dasharray="{circumference:.1f}" stroke-dashoffset="{offset:.1f}"
                transform="rotate(-90 60 60)" />
        <text x="60" y="57" text-anchor="middle" fill="#FFFFFF" font-size="20" font-weight="800">{int(round(pct))}<tspan font-size="12" fill="#94A3B8">/100</tspan></text>
        <text x="60" y="75" text-anchor="middle" fill="#94A3B8" font-size="9.5" font-weight="600">AI Resilience</text>
      </svg>
    </div>
    """


# -----------------------------------------------------------------------------
# 4. TOP HEADER, VIEW TABS & GRADIENT LEGEND
# -----------------------------------------------------------------------------
top_left, top_right = st.columns([2.4, 1])
with top_left:
    st.markdown('<div class="hero-title">AI Exposure Overview</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-sub">Explore & compare 38 IT occupations by AI resilience, 2025–2035 demand growth, and median wage</div>',
        unsafe_allow_html=True,
    )
with top_right:
    search_query = st.text_input("Search", placeholder="Search 38 IT roles...", label_visibility="collapsed")

ctrl_col1, ctrl_col2 = st.columns([1.8, 1.7])
with ctrl_col1:
    view_mode = st.pills(
        "Sort & View",
        options=["AI Resilience", "Top Demand Growth", "Top Median Wage"],
        default="AI Resilience",
        label_visibility="collapsed",
    )
with ctrl_col2:
    st.markdown(
        """
        <div class="legend-bar-box">
            <span style="color:#94A3B8; font-weight:600;">Bar Color (AI Resilience):</span>
            <span class="legend-item">
                <span class="legend-swatch" style="background:linear-gradient(90deg,#06B6D4,#10B981,#34D399);"></span>
                High (65+)
            </span>
            <span class="legend-item">
                <span class="legend-swatch" style="background:linear-gradient(90deg,#FACC15,#F59E0B,#EA580C);"></span>
                Medium (50–64)
            </span>
            <span class="legend-item">
                <span class="legend-swatch" style="background:linear-gradient(90deg,#EF4444,#EC4899,#D946EF);"></span>
                Low (&lt;50)
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Apply search & sorting
filtered = occ_df.copy()
if search_query:
    filtered = filtered[filtered["Title"].str.contains(search_query.strip(), case=False, na=False)]

if view_mode == "Top Demand Growth":
    filtered = filtered.sort_values("Job Growth %", ascending=False)
elif view_mode == "Top Median Wage":
    filtered = filtered.sort_values("Median Wage", ascending=False)
else:
    filtered = filtered.sort_values("AI Resilience Score", ascending=False)

# -----------------------------------------------------------------------------
# 5. MAIN LAYOUT: ROLE LIST (LEFT) + DETAIL DRAWER (RIGHT)
# -----------------------------------------------------------------------------
has_drawer = st.session_state.selected_soc is not None
if has_drawer:
    list_col, drawer_col = st.columns([1.45, 1.0], gap="large")
else:
    (list_col,) = st.columns([1])

col_ratios = [2.05, 0.95, 2.2, 0.85, 0.85] if has_drawer else [2.1, 0.75, 2.35, 0.85, 0.85]

with list_col:
    with st.container(border=True):
        if view_mode == "Top Demand Growth":
            bar_header = "2025–2035 Job Growth"
            second_col_header = "Growth"
        elif view_mode == "Top Median Wage":
            bar_header = "Median Annual Wage"
            second_col_header = "Salary"
        else:
            bar_header = "AI Resilience Score (0–100)"
            second_col_header = "Salary"

        h_name, h_btn, h_bar, h_m1, h_m2 = st.columns(col_ratios, gap="small")
        with h_name:
            st.markdown(f'<div class="col-header">Occupation ({len(filtered)})</div>', unsafe_allow_html=True)
        with h_btn:
            st.markdown('<div class="col-header">Details</div>', unsafe_allow_html=True)
        with h_bar:
            st.markdown(f'<div class="col-header">{bar_header}</div>', unsafe_allow_html=True)
        with h_m1:
            st.markdown('<div class="col-header">AI Score</div>', unsafe_allow_html=True)
        with h_m2:
            st.markdown(f'<div class="col-header">{second_col_header}</div>', unsafe_allow_html=True)

        st.markdown("<hr style='margin:0.45rem 0 0.8rem 0; border-color:rgba(148,163,184,0.14);'>", unsafe_allow_html=True)

        if filtered.empty:
            st.info("No occupations match your current search.")
        else:
            max_growth = max(occ_df["Job Growth %"].max(), 1)
            max_wage = max(occ_df["Median Wage"].max(), 1)

            for _, row in filtered.iterrows():
                soc = str(row["O*NET-SOC Code"])
                title = str(row["Title"])
                res_score = float(row["AI Resilience Score"]) if pd.notna(row["AI Resilience Score"]) else 50.0
                tier = str(row["Resilience Tier"]) if pd.notna(row["Resilience Tier"]) else "Medium"
                growth = row["Job Growth %"]
                wage = row["Median Wage"]

                if view_mode == "Top Demand Growth" and pd.notna(growth):
                    bar_pct = max(8.0, min(100.0, (float(growth) / max_growth) * 100.0))
                elif view_mode == "Top Median Wage" and pd.notna(wage):
                    bar_pct = max(8.0, min(100.0, (float(wage) / max_wage) * 100.0))
                else:
                    bar_pct = max(8.0, min(100.0, res_score))

                fill_cls = f"bar-fill-{tier.lower()}"
                pill_cls = f"pill-{tier.lower()}"
                is_selected = st.session_state.selected_soc == soc
                title_cls = "role-label role-label-active" if is_selected else "role-label"

                growth_str = f"{growth:+.0f}%" if pd.notna(growth) else "N/A"
                wage_str = f"${wage/1000:,.0f}k" if pd.notna(wage) else "N/A"

                c_name, c_btn, c_bar, c_m1, c_m2 = st.columns(col_ratios, gap="small")
                with c_name:
                    st.markdown(f'<div class="{title_cls}">{html.escape(title)}</div>', unsafe_allow_html=True)
                with c_btn:
                    if st.button("Explore", key=f"exp_{soc}"):
                        st.session_state.selected_soc = soc
                        st.rerun()
                with c_bar:
                    st.markdown(
                        f'<div class="bar-track"><div class="{fill_cls}" style="width:{bar_pct:.1f}%;"></div></div>',
                        unsafe_allow_html=True,
                    )
                with c_m1:
                    st.markdown(
                        f'<div style="padding-top:3px;"><span class="metric-pill {pill_cls}">{int(round(res_score))}/100</span></div>',
                        unsafe_allow_html=True,
                    )
                with c_m2:
                    second_val = growth_str if view_mode == "Top Demand Growth" else wage_str
                    st.markdown(
                        f'<div style="padding-top:3px;"><span class="metric-pill">{second_val}</span></div>',
                        unsafe_allow_html=True,
                    )

# -----------------------------------------------------------------------------
# 6. RIGHT-HAND COMPACT DRAWER (OCCUPATION DETAILS)
# -----------------------------------------------------------------------------
if has_drawer:
    with drawer_col:
        role_row = occ_df[occ_df["O*NET-SOC Code"] == st.session_state.selected_soc].iloc[0]
        soc_code = str(role_row["O*NET-SOC Code"])
        role_tier = str(role_row["Resilience Tier"]) if pd.notna(role_row["Resilience Tier"]) else "Medium"

        with st.container(border=True):
            if st.button("✕ Close", key="close_drawer"):
                st.session_state.selected_soc = None
                st.rerun()

            st.markdown(f'<div class="drawer-header">{html.escape(str(role_row["Title"]))}</div>', unsafe_allow_html=True)

            st.markdown(
                render_ring_gauge(role_row["AI Resilience Score"], role_tier),
                unsafe_allow_html=True,
            )

            st.markdown(
                f'<div class="drawer-desc">{html.escape(str(role_row["Description"]))}</div>',
                unsafe_allow_html=True,
            )

            wage_disp = f"${role_row['Median Wage']:,.0f}" if pd.notna(role_row["Median Wage"]) else "N/A"
            growth_disp = f"{role_row['Job Growth %']:+.0f}%" if pd.notna(role_row["Job Growth %"]) else "N/A"
            openings_disp = f"{role_row['Annual Openings']:,.0f}/yr" if pd.notna(role_row["Annual Openings"]) else "N/A"

            st.markdown(
                f"""
                <div class="kpi-strip">
                  <div class="kpi-box">
                    <div class="kpi-label">2025–35 Growth</div>
                    <div class="kpi-val" style="color:#34D399;">{growth_disp}</div>
                  </div>
                  <div class="kpi-box">
                    <div class="kpi-label">Median Wage</div>
                    <div class="kpi-val">{wage_disp}</div>
                  </div>
                  <div class="kpi-box">
                    <div class="kpi-label">Openings</div>
                    <div class="kpi-val">{openings_disp}</div>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            role_tasks = tasks_df[tasks_df["O*NET-SOC Code"] == soc_code].drop_duplicates(subset=["Task"]).copy()
            auto_tasks = role_tasks[role_tasks["AI Task Group"] == "AI-Automated"]
            human_tasks = role_tasks[role_tasks["AI Task Group"] == "Human-Led"]

            with st.expander("Tasks AI Automates", expanded=True):
                if auto_tasks.empty:
                    st.caption("No high-penetration tasks recorded for this role.")
                else:
                    for _, t in auto_tasks.head(8).iterrows():
                        pen_val = t["Task Penetration"]
                        pen = f" ({pen_val*100:.0f}% AI)" if pd.notna(pen_val) and pen_val <= 1 else ""
                        st.markdown(
                            f'<div class="task-item task-auto">{html.escape(str(t["Task"]))}<span style="color:#FB7185; font-size:0.75rem;">{pen}</span></div>',
                            unsafe_allow_html=True,
                        )

            with st.expander("Tasks Requiring Humans", expanded=False):
                if human_tasks.empty:
                    st.caption("No human-led tasks recorded.")
                else:
                    for _, t in human_tasks.head(8).iterrows():
                        st.markdown(
                            f'<div class="task-item task-human">{html.escape(str(t["Task"]))}</div>',
                            unsafe_allow_html=True,
                        )

            with st.expander("Core Skills & Tools (Hover for AI Reason)", expanded=True):
                cat_choice = st.pills(
                    "Skill Category",
                    options=["All", "Skills", "Knowledge", "Software", "Abilities"],
                    default="All",
                    label_visibility="collapsed",
                )
                cat_map = {
                    "Skills": ["skill"],
                    "Knowledge": ["knowledge"],
                    "Software": ["software skill"],
                    "Abilities": ["ability"],
                }
                role_skills = skills_df[skills_df["O*NET-SOC Code"] == soc_code].copy()
                if cat_choice and cat_choice != "All":
                    role_skills = role_skills[role_skills["Category"].isin(cat_map[cat_choice])]
                else:
                    role_skills = role_skills[role_skills["Category"].isin(["skill", "knowledge", "software skill", "ability"])]

                role_skills = (
                    role_skills.sort_values(by=["Data Value", "Skill Resilience"], ascending=[False, False], na_position="last")
                    .drop_duplicates(subset=["Element Name"])
                    .head(18)
                )

                if role_skills.empty:
                    st.caption("No items in this category for the selected role.")
                else:
                    chips_html = ['<div class="skill-wrap">']
                    for _, s in role_skills.iterrows():
                        s_name = html.escape(str(s["Element Name"]))
                        s_res = float(s["Skill Resilience"]) if pd.notna(s["Skill Resilience"]) else 50.0
                        s_reason = html.escape(str(s["Reason for Rank"])) if pd.notna(s["Reason for Rank"]) else "Scored via O*NET rubric."
                        chip_cls = "chip-high" if s_res >= 65 else ("chip-medium" if s_res >= 50 else "chip-low")
                        tooltip = f"AI Resilience: {int(round(s_res))}/100 — {s_reason}"
                        chips_html.append(
                            f'<span class="skill-chip {chip_cls}" title="{tooltip}">'
                            f'{s_name}<span class="chip-score">{int(round(s_res))}</span></span>'
                        )
                    chips_html.append("</div>")
                    st.markdown("".join(chips_html), unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 7. METHODOLOGY NOTE & DATA LIMITATIONS FOOTER
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="study-note">
        <strong>Methodology Note:</strong>
        All occupation profiles, salaries, openings, and 2025–2035 demand projections come from U.S. datasets (<strong>O*NET</strong>, <strong>U.S. Bureau of Labor Statistics</strong>, and <strong>Hugging Face</strong>) and reflect U.S. labor market conditions—pay and job growth in other countries may differ. Because BLS and Hugging Face group IT into 21 broader categories while O*NET lists 38 detailed roles, several roles share the same market and exposure figures.
        AI Resilience scores combine real-world task exposure with skill ratings on a 5–95 scale: <strong>Low (5–49)</strong> for text, basic code, and simple math that AI already generates; <strong>Medium (50–64)</strong> for technical systems where AI assists but humans check and connect the work; and <strong>High (65–95)</strong> for working with people, leadership, and real-world responsibility. Scores reflect structured judgment rather than exact predictions—hover over any <strong>Skill/Tool badge</strong> in the detail view to inspect the scoring reason.
    </div>
    """,
    unsafe_allow_html=True,
)