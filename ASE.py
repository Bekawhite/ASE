import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="ENGAGE 2.0 — Visual Story",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Palette ──────────────────────────────────────────────────────────────────
PURPLE      = "#534AB7"
PURPLE_L    = "#EEEDFE"
PURPLE_D    = "#3C3489"
TEAL        = "#1D9E75"
TEAL_L      = "#E1F5EE"
TEAL_D      = "#085041"
CORAL       = "#D85A30"
CORAL_L     = "#FAECE7"
CORAL_D     = "#712B13"
AMBER       = "#BA7517"
AMBER_L     = "#FAEEDA"
GRAY_L      = "#F5F4F0"
GRAY_MID    = "#888780"
GRAY_D      = "#2C2C2A"
WHITE       = "#FFFFFF"

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
    background: #FAFAF8;
    color: {GRAY_D};
}}
.stApp {{ background: #FAFAF8; }}
section[data-testid="stSidebar"] {{ display: none; }}
.block-container {{ padding: 0 !important; max-width: 100% !important; }}

/* ── Hero ── */
.hero {{
    background: {PURPLE};
    padding: 72px 10vw 60px;
    position: relative;
    overflow: hidden;
}}
.hero::before {{
    content: "";
    position: absolute; top: -60px; right: -60px;
    width: 420px; height: 420px;
    border-radius: 50%;
    background: {PURPLE_D};
    opacity: 0.5;
}}
.hero-kicker {{
    font-family: 'Sora', sans-serif;
    font-size: 11px; font-weight: 600;
    letter-spacing: 0.18em; text-transform: uppercase;
    color: #AFA9EC; margin-bottom: 14px;
}}
.hero-title {{
    font-family: 'DM Serif Display', serif;
    font-size: clamp(38px, 5vw, 62px);
    color: {WHITE}; line-height: 1.1;
    margin-bottom: 16px; position: relative;
}}
.hero-sub {{
    font-size: 16px; color: #CECBF6;
    max-width: 540px; line-height: 1.7;
    margin-bottom: 28px;
}}
.hero-tags {{ display: flex; gap: 8px; flex-wrap: wrap; }}
.hero-tag {{
    background: {PURPLE_D}; color: #AFA9EC;
    border-radius: 20px; padding: 5px 14px;
    font-size: 11px; font-weight: 500;
    letter-spacing: 0.04em;
}}

/* ── Section wrapper ── */
.section {{
    padding: 56px 10vw 0;
}}
.section-last {{ padding-bottom: 72px; }}
.section-kicker {{
    font-family: 'Sora', sans-serif;
    font-size: 10px; font-weight: 600;
    letter-spacing: 0.18em; text-transform: uppercase;
    color: {GRAY_MID}; margin-bottom: 8px;
}}
.section-title {{
    font-family: 'DM Serif Display', serif;
    font-size: clamp(22px, 3vw, 32px);
    color: {GRAY_D}; margin-bottom: 6px;
}}
.section-body {{
    font-size: 15px; color: {GRAY_MID};
    line-height: 1.75; max-width: 640px;
    margin-bottom: 28px;
}}
.divider {{
    height: 1px; background: #E8E6E0;
    margin: 0 10vw 48px;
}}

/* ── Stat cards ── */
.stat-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 14px; margin-bottom: 36px;
}}
.stat-card {{
    background: {WHITE};
    border: 1px solid #E8E6E0;
    border-radius: 14px;
    padding: 22px 20px 18px;
    text-align: center;
}}
.stat-num {{
    font-family: 'Sora', sans-serif;
    font-size: 42px; font-weight: 700;
    line-height: 1; margin-bottom: 4px;
}}
.stat-label {{
    font-size: 12px; color: {GRAY_MID};
    font-weight: 500; letter-spacing: 0.04em;
}}

/* ── Region tags ── */
.region-grid {{
    display: flex; flex-wrap: wrap; gap: 8px;
    margin-bottom: 28px;
}}
.region-tag {{
    border-radius: 8px; padding: 8px 16px;
    font-size: 12px; font-weight: 500;
}}

/* ── Roadmap cards ── */
.roadmap-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px; margin-bottom: 36px;
}}
.roadmap-card {{
    border-radius: 14px;
    padding: 22px 20px;
    border: 1px solid transparent;
}}
.roadmap-phase {{
    font-family: 'Sora', sans-serif;
    font-size: 10px; font-weight: 700;
    letter-spacing: 0.14em; text-transform: uppercase;
    margin-bottom: 12px;
}}
.roadmap-item {{
    font-size: 13px; line-height: 2;
    display: flex; align-items: center; gap: 8px;
}}
.dot {{ width: 6px; height: 6px; border-radius: 50%; flex-shrink: 0; }}

/* ── Partner cards ── */
.partner-card {{
    background: {WHITE};
    border: 1px solid #E8E6E0;
    border-radius: 14px;
    padding: 22px 24px;
    margin-bottom: 14px;
}}
.partner-header {{
    display: flex; align-items: flex-start;
    justify-content: space-between; gap: 16px;
    margin-bottom: 8px;
}}
.partner-title {{
    font-family: 'Sora', sans-serif;
    font-size: 14px; font-weight: 600;
    color: {GRAY_D};
}}
.partner-org {{
    font-size: 12px; color: {GRAY_MID}; margin-top: 2px;
}}
.partner-badge {{
    border-radius: 20px; padding: 3px 12px;
    font-size: 10px; font-weight: 600;
    letter-spacing: 0.06em; white-space: nowrap;
}}
.partner-items {{
    font-size: 13px; color: {GRAY_MID};
    line-height: 1.9; margin-top: 8px;
    border-top: 1px solid #F0EEE8; padding-top: 8px;
}}

/* ── Pipeline steps ── */
.pipeline {{
    display: flex; flex-wrap: wrap;
    align-items: center; gap: 0;
    margin-bottom: 36px;
}}
.pipe-step {{
    background: {WHITE};
    border: 1px solid #E8E6E0;
    border-radius: 10px;
    padding: 12px 18px;
    font-size: 13px; font-weight: 500;
    color: {GRAY_D};
    white-space: nowrap;
}}
.pipe-arrow {{
    color: {GRAY_MID}; font-size: 18px;
    padding: 0 6px;
}}

/* ── CTA ── */
.cta-box {{
    background: {TEAL_L};
    border: 1px solid #9FE1CB;
    border-radius: 18px;
    padding: 44px 48px;
    text-align: center;
    margin: 0 10vw 72px;
}}
.cta-title {{
    font-family: 'DM Serif Display', serif;
    font-size: 28px; color: {TEAL_D};
    margin-bottom: 10px;
}}
.cta-body {{
    font-size: 15px; color: {TEAL_D};
    opacity: 0.8; max-width: 520px;
    margin: 0 auto;
}}

/* Plotly overrides */
.js-plotly-plot .plotly .modebar {{ display: none !important; }}
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# HERO
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero">
  <div class="hero-kicker">A Takeda Pharmaceuticals Initiative · 2024–2028</div>
  <div class="hero-title">ENabling Girls in AI<br>&amp; Growing Expertise</div>
  <div class="hero-sub">
    Training girls and young women across Kenya in data science,
    machine learning, and AI — to solve Africa's greatest public health challenges.
  </div>
  <div class="hero-tags">
    <span class="hero-tag">University of Nairobi</span>
    <span class="hero-tag">UCSF</span>
    <span class="hero-tag">6 Regional Universities</span>
    <span class="hero-tag">MoE Approved</span>
    <span class="hero-tag">329 Trained</span>
  </div>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# NAV TABS
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

tabs = st.tabs([
    "🌍  The Problem",
    "🎯  Vision & Why Girls",
    "⚙️  How It Works",
    "📍  Regional Network",
    "📊  Achievements",
    "🚀  Phase 2 Roadmap",
    "🌐  Ecosystem",
    "🤝  Partnerships",
])


# ─── TAB 1: THE PROBLEM ───────────────────────────────────────────────────────
with tabs[0]:
    st.markdown("""
    <div class="section">
      <div class="section-kicker">The Challenge</div>
      <div class="section-title">Africa's opportunity — and its gap</div>
      <div class="section-body">
        The future of employment is driven by technology. Yet women make up only 30% of AI experts
        globally. Africa faces a double burden of disease — demanding locally-built, data-driven solutions
        that only a trained local workforce can deliver.
      </div>
      <div class="stat-grid">
        <div class="stat-card">
          <div class="stat-num" style="color:{PURPLE}">30%</div>
          <div class="stat-label">of global AI experts are women</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" style="color:{CORAL}">2×</div>
          <div class="stat-label">disease burden — infectious + chronic</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" style="color:{TEAL}">&lt;5%</div>
          <div class="stat-label">of African women in data science roles</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" style="color:{AMBER}">4B+</div>
          <div class="stat-label">Africans by 2050 — the pipeline is now</div>
        </div>
      </div>
    </div>
    """.format(PURPLE=PURPLE, CORAL=CORAL, TEAL=TEAL, AMBER=AMBER), unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])
    with col1:
        st.markdown("**Gender gap in AI expertise — globally**")
        fig = go.Figure(go.Pie(
            values=[30, 70],
            labels=["Women", "Men"],
            hole=0.65,
            marker_colors=[PURPLE, "#E8E6E0"],
            textinfo="none",
            hovertemplate="%{label}: %{value}%<extra></extra>",
        ))
        fig.add_annotation(text="<b>30%</b><br>Women", x=0.5, y=0.5,
                           font_size=18, font_color=PURPLE,
                           showarrow=False, align="center")
        fig.update_layout(
            height=260, margin=dict(l=0, r=0, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=True,
            legend=dict(font_size=12, x=1, y=0.5),
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("**Africa's disease burden**")
        fig2 = go.Figure(go.Bar(
            x=["Infectious", "Chronic", "Maternal", "Injury"],
            y=[45, 32, 13, 10],
            marker_color=[CORAL, AMBER, PURPLE, GRAY_MID],
            text=["45%", "32%", "13%", "10%"],
            textposition="outside",
        ))
        fig2.update_layout(
            height=260, margin=dict(l=0, r=0, t=30, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            yaxis=dict(showgrid=False, showticklabels=False),
            xaxis=dict(showgrid=False),
            showlegend=False,
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ─── TAB 2: VISION & WHY GIRLS ────────────────────────────────────────────────
with tabs[1]:
    st.markdown(f"""
    <div class="section">
      <div class="section-kicker">The Vision</div>
      <div class="section-title">From survey insight to national programme</div>
      <div class="section-body">
        A 2022 survey revealed stark gender disparity in data science. That evidence became the
        foundation for a deliberate, targeted intervention — girls first, because the gap is widest there.
      </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Why girls?")
        steps = [
            ("2022 Survey", PURPLE_L, PURPLE_D),
            ("Gender gap identified", PURPLE_L, PURPLE_D),
            ("Women underrepresented in AI", CORAL_L, CORAL_D),
            ("Focused intervention designed", TEAL_L, TEAL_D),
            ("Evidence-based programme", TEAL_L, TEAL_D),
        ]
        for label, bg, fg in steps:
            st.markdown(
                f'<div style="background:{bg};color:{fg};border-radius:10px;'
                f'padding:12px 18px;margin-bottom:8px;font-size:14px;font-weight:500;">'
                f'{label}</div>',
                unsafe_allow_html=True,
            )

    with col2:
        st.markdown("#### The ENGAGE vision chain")
        vision_steps = [
            ("Girls & Young Women", PURPLE),
            ("Data Science & AI Skills", PURPLE),
            ("Public Health Applications", TEAL),
            ("African Innovators", TEAL),
            ("Healthier Communities", TEAL),
        ]
        labels = [v[0] for v in vision_steps]
        colors_v = [v[1] for v in vision_steps]
        fig = go.Figure(go.Funnel(
            y=labels,
            x=[100, 90, 80, 70, 60],
            textinfo="label",
            marker=dict(color=colors_v, line=dict(width=0)),
            connector=dict(line=dict(color="#E8E6E0", width=1)),
        ))
        fig.update_layout(
            height=320, margin=dict(l=0, r=0, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False,
            yaxis=dict(showgrid=False),
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown(f"""
    <div style="background:{PURPLE_L};border-radius:14px;padding:24px 28px;margin:0 0 40px;">
      <div style="font-family:'Sora',sans-serif;font-size:11px;font-weight:700;
           letter-spacing:0.12em;text-transform:uppercase;color:{PURPLE};margin-bottom:8px;">
        Project Timeline
      </div>
      <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px;text-align:center;">
        {''.join([
            f'<div style="background:white;border-radius:10px;padding:12px 8px;">'
            f'<div style="font-weight:700;color:{PURPLE_D};font-size:16px;">{y}</div>'
            f'<div style="font-size:11px;color:{GRAY_MID};margin-top:3px;">{desc}</div></div>'
            for y, desc in [
                ("2022","Survey &amp; research"),
                ("2023","Programme design"),
                ("2024","Phase 1 launch"),
                ("2026","Phase 2 begins"),
                ("2028","National scale"),
            ]
        ])}
      </div>
    </div>
    """.format(PURPLE=PURPLE, PURPLE_L=PURPLE_L, PURPLE_D=PURPLE_D, GRAY_MID=GRAY_MID),
    unsafe_allow_html=True)


# ─── TAB 3: HOW IT WORKS ─────────────────────────────────────────────────────
with tabs[2]:
    st.markdown(f"""
    <div class="section">
      <div class="section-kicker">Programme Design</div>
      <div class="section-title">From application to employment</div>
      <div class="section-body">
        A rigorous selection process followed by tiered training ensures quality at every stage —
        from high school curiosity to university-level AI projects.
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Pipeline flow
    pipeline = [
        "Advertisement", "Applications", "Math Contest",
        "Interviews", "Selection", "Tier 1 Training",
        "Tier 2 Training", "Tier 3 Training", "Internship", "Employment / Innovation"
    ]
    pipe_html = '<div class="pipeline" style="padding:0 10vw 32px;">'
    for i, step in enumerate(pipeline):
        bg = [PURPLE_L, PURPLE_L, PURPLE_L, PURPLE_L, PURPLE_L,
              TEAL_L, TEAL_L, TEAL_L, AMBER_L, CORAL_L][i]
        fg = [PURPLE_D, PURPLE_D, PURPLE_D, PURPLE_D, PURPLE_D,
              TEAL_D, TEAL_D, TEAL_D, AMBER, CORAL_D][i]
        pipe_html += f'<div class="pipe-step" style="background:{bg};color:{fg};border-color:{bg};">{step}</div>'
        if i < len(pipeline) - 1:
            pipe_html += '<div class="pipe-arrow">→</div>'
    pipe_html += '</div>'
    st.markdown(pipe_html, unsafe_allow_html=True)

    # Three tiers
    st.markdown('<div style="padding:0 10vw;">', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    tier_data = [
        (c1, "Tier 1", "High School", PURPLE, PURPLE_L, PURPLE_D,
         ["Foundational data literacy", "Introduction to Python", "Basic statistics", "Public health concepts"]),
        (c2, "Tier 2", "TVET & College", TEAL, TEAL_L, TEAL_D,
         ["Intermediate data analysis", "Machine learning basics", "Health data applications", "Real-world projects"]),
        (c3, "Tier 3", "University", CORAL, CORAL_L, CORAL_D,
         ["Advanced AI/ML methods", "Research-grade projects", "Peer-reviewed publications", "Innovation leadership"]),
    ]
    for col, tier, level, color, bg, fg, items in tier_data:
        with col:
            st.markdown(
                f'<div style="background:{bg};border-radius:14px;padding:22px 20px;">'
                f'<div style="font-family:Sora,sans-serif;font-size:10px;font-weight:700;'
                f'letter-spacing:0.14em;text-transform:uppercase;color:{fg};margin-bottom:4px;">{tier}</div>'
                f'<div style="font-size:16px;font-weight:600;color:{fg};margin-bottom:12px;">{level}</div>'
                + "".join([
                    f'<div style="font-size:13px;color:{fg};opacity:0.85;'
                    f'line-height:2;display:flex;align-items:center;gap:8px;">'
                    f'<span style="width:5px;height:5px;border-radius:50%;'
                    f'background:{color};flex-shrink:0;display:inline-block;"></span>{item}</div>'
                    for item in items
                ]) + '</div>',
                unsafe_allow_html=True,
            )
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("<div style='height:40px'></div>", unsafe_allow_html=True)


# ─── TAB 4: REGIONAL NETWORK ──────────────────────────────────────────────────
with tabs[3]:
    st.markdown(f"""
    <div class="section">
      <div class="section-kicker">Geography</div>
      <div class="section-title">A national training network</div>
      <div class="section-body">
        Six regional universities — chosen to ensure geographic equity across Kenya — form the
        backbone of the ENGAGE training ecosystem, with UoN and UCSF providing technical backbone.
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Kenya university map
    universities = pd.DataFrame({
        "name": ["Pwani University", "SEKU", "Meru University", "DeKUT", "Kabarak", "JOOUST", "UoN (Hub)"],
        "region": ["Coast", "South East", "East", "Central", "Rift Valley", "Nyanza/Western", "Nairobi Hub"],
        "lat": [-3.32, -1.87, 0.05, -0.39, -0.22, 0.09, -1.286],
        "lon": [40.12, 38.54, 37.65, 36.97, 35.99, 34.76, 36.817],
        "trainees": [60, 55, 52, 54, 52, 56, 0],
        "color": [PURPLE, CORAL, AMBER, TEAL, CORAL, PURPLE, "#E8E6E0"],
    })

    fig = go.Figure()
    for _, row in universities.iterrows():
        is_hub = row["name"] == "UoN (Hub)"
        fig.add_trace(go.Scattermapbox(
            lat=[row["lat"]], lon=[row["lon"]],
            mode="markers+text",
            marker=dict(
                size=22 if is_hub else 16,
                color=row["color"],
                opacity=0.9,
            ),
            text=[row["name"]],
            textposition="top right",
            textfont=dict(size=11, color=GRAY_D),
            hovertemplate=f"<b>{row['name']}</b><br>{row['region']}"
                          + (f"<br>~{row['trainees']} trainees" if row["trainees"] else "")
                          + "<extra></extra>",
            showlegend=False,
        ))

    fig.update_layout(
        mapbox=dict(
            style="carto-positron",
            center=dict(lat=-0.5, lon=37.5),
            zoom=5.8,
        ),
        margin=dict(l=0, r=0, t=0, b=0),
        height=440,
        paper_bgcolor="rgba(0,0,0,0)",
    )
    st.markdown('<div style="padding:0 10vw 28px;">', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Region tags
    regions_html = '<div class="region-grid" style="padding:0 10vw 40px;">'
    region_data = [
        ("Coast", "Pwani University", PURPLE_L, PURPLE_D),
        ("South East", "SEKU", CORAL_L, CORAL_D),
        ("East", "Meru University", AMBER_L, AMBER),
        ("Central", "DeKUT", TEAL_L, TEAL_D),
        ("Rift Valley", "Kabarak", CORAL_L, CORAL_D),
        ("Nyanza/Western", "JOOUST", PURPLE_L, PURPLE_D),
    ]
    for region, uni, bg, fg in region_data:
        regions_html += (
            f'<div class="region-tag" style="background:{bg};color:{fg};">'
            f'<strong>{region}</strong> · {uni}</div>'
        )
    regions_html += '</div>'
    st.markdown(regions_html, unsafe_allow_html=True)


# ─── TAB 5: ACHIEVEMENTS ──────────────────────────────────────────────────────
with tabs[4]:
    st.markdown(f"""
    <div class="section">
      <div class="section-kicker">Phase 1 · Impact</div>
      <div class="section-title">Proof of success</div>
      <div class="section-body">
        In just two years, ENGAGE has built validated systems, trained hundreds, and secured
        national recognition — a foundation ready to scale.
      </div>
      <div class="stat-grid">
        <div class="stat-card">
          <div class="stat-num" style="color:{PURPLE}">329</div>
          <div class="stat-label">Total beneficiaries trained</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" style="color:{TEAL}">6</div>
          <div class="stat-label">Regional universities</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" style="color:{CORAL}">50</div>
          <div class="stat-label">Internship sites</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" style="color:{AMBER}">3</div>
          <div class="stat-label">Validated curricula</div>
        </div>
      </div>
    </div>
    """.format(PURPLE=PURPLE, TEAL=TEAL, CORAL=CORAL, AMBER=AMBER), unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])
    with col1:
        st.markdown("**Trainees by tier**")
        fig = go.Figure(go.Bar(
            x=["Tier 1 (High School)", "Tier 2 (TVET/College)", "Tier 3 (University)"],
            y=[120, 104, 105],
            marker_color=[PURPLE, TEAL, CORAL],
            text=["120", "104", "105"],
            textposition="outside",
            width=0.5,
        ))
        fig.update_layout(
            height=300, margin=dict(l=0, r=0, t=20, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            yaxis=dict(showgrid=False, showticklabels=False, range=[0, 140]),
            xaxis=dict(showgrid=False),
            showlegend=False,
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("**Programme milestones**")
        milestones = [
            ("✓", "Curricula developed & validated", TEAL_L, TEAL_D),
            ("✓", "Infrastructure deployed at 6 sites", TEAL_L, TEAL_D),
            ("✓", "Faculty capacity built", TEAL_L, TEAL_D),
            ("✓", "50 internship sites secured", TEAL_L, TEAL_D),
            ("✓", "MoE approval for national rollout", PURPLE_L, PURPLE_D),
        ]
        for icon, text, bg, fg in milestones:
            st.markdown(
                f'<div style="background:{bg};border-radius:10px;padding:10px 14px;'
                f'margin-bottom:8px;font-size:13px;color:{fg};font-weight:500;">'
                f'{icon}  {text}</div>',
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:40px'></div>", unsafe_allow_html=True)


# ─── TAB 6: PHASE 2 ROADMAP ───────────────────────────────────────────────────
with tabs[5]:
    st.markdown(f"""
    <div class="section">
      <div class="section-kicker">Phase 2.0</div>
      <div class="section-title">The expansion roadmap</div>
      <div class="section-body">
        Building on proven success, Phase 2 scales intake, broadens inclusion, and plants
        the seeds of a national innovation ecosystem.
      </div>
    </div>
    """, unsafe_allow_html=True)

    roadmap_html = '<div class="roadmap-grid" style="padding:0 10vw 36px;">'
    roadmap_data = [
        ("Short term", PURPLE, PURPLE_L, PURPLE_D, [
            "Increase to 25 per centre",
            "New UoN UNITID centre",
            "Self-sponsored module",
            "Remote jobs pipeline",
            "Strengthen internship sites",
        ]),
        ("Medium term", TEAL, TEAL_L, TEAL_D, [
            "Open to boys & young men",
            "Disability-inclusive content",
            "Accessible equipment",
            "Online self-paced modules",
        ]),
        ("Long term", CORAL, CORAL_L, CORAL_D, [
            "5 new regional centres",
            "Marsabit, Garissa, Kakamega",
            "Kisii, West Pokot",
            "National innovation hub",
        ]),
    ]
    for phase, color, bg, fg, items in roadmap_data:
        roadmap_html += (
            f'<div class="roadmap-card" style="background:{bg};border-color:{bg};">'
            f'<div class="roadmap-phase" style="color:{color};">{phase}</div>'
            + "".join([
                f'<div class="roadmap-item" style="color:{fg};">'
                f'<span class="dot" style="background:{color};"></span>{item}</div>'
                for item in items
            ])
            + '</div>'
        )
    roadmap_html += '</div>'
    st.markdown(roadmap_html, unsafe_allow_html=True)

    # Timeline chart
    st.markdown('<div style="padding:0 10vw;">', unsafe_allow_html=True)
    df = pd.DataFrame([
        dict(Phase="Short term", Start="2026-01-01", End="2026-12-31", Resource="short"),
        dict(Phase="Medium term", Start="2027-01-01", End="2027-12-31", Resource="medium"),
        dict(Phase="Long term",   Start="2027-06-01", End="2028-12-31", Resource="long"),
    ])
    fig = px.timeline(df, x_start="Start", x_end="End", y="Phase",
                      color="Resource",
                      color_discrete_map={"short": PURPLE, "medium": TEAL, "long": CORAL})
    fig.update_layout(
        height=200, margin=dict(l=0, r=0, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
        yaxis=dict(showgrid=False),
        xaxis=dict(showgrid=False, title=""),
    )
    fig.update_traces(marker_line_width=0)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ─── TAB 7: ECOSYSTEM ────────────────────────────────────────────────────────
with tabs[6]:
    st.markdown(f"""
    <div class="section">
      <div class="section-kicker">The Bigger Picture</div>
      <div class="section-title">A national innovation ecosystem</div>
      <div class="section-body">
        ENGAGE is not just a training programme. It is the seed of a national ecosystem
        connecting AI talent, public health research, employment, and innovation.
      </div>
    </div>
    """, unsafe_allow_html=True)

    import math
    nodes = [
        "AI Workforce", "Public Health Innovation", "Employment",
        "Gender Equity", "Research", "Startups",
        "Community Health", "Remote Jobs",
    ]
    n = len(nodes)
    angle_step = 2 * math.pi / n
    r = 1.8
    node_x = [r * math.cos(i * angle_step - math.pi/2) for i in range(n)]
    node_y = [r * math.sin(i * angle_step - math.pi/2) for i in range(n)]
    node_colors = [PURPLE, TEAL, CORAL, PURPLE, AMBER, CORAL, TEAL, AMBER]

    edge_x, edge_y = [], []
    for x, y in zip(node_x, node_y):
        edge_x += [0, x, None]
        edge_y += [0, y, None]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=edge_x, y=edge_y,
        mode="lines",
        line=dict(color="#E8E6E0", width=1.5),
        hoverinfo="none", showlegend=False,
    ))
    fig.add_trace(go.Scatter(
        x=node_x, y=node_y,
        mode="markers+text",
        marker=dict(size=22, color=node_colors, opacity=0.9, line=dict(width=0)),
        text=nodes,
        textposition="middle center",
        textfont=dict(size=10, color=WHITE),
        hovertemplate="%{text}<extra></extra>",
        showlegend=False,
    ))
    # Centre node
    fig.add_trace(go.Scatter(
        x=[0], y=[0],
        mode="markers+text",
        marker=dict(size=52, color=PURPLE, opacity=1, line=dict(width=0)),
        text=["ENGAGE"],
        textposition="middle center",
        textfont=dict(size=14, color=WHITE, family="Sora, sans-serif"),
        hoverinfo="none", showlegend=False,
    ))
    fig.update_layout(
        height=460,
        margin=dict(l=20, r=20, t=20, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False, range=[-2.8, 2.8]),
        yaxis=dict(showgrid=False, showticklabels=False, zeroline=False, range=[-2.8, 2.8]),
    )
    st.markdown('<div style="padding:0 10vw 40px;">', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ─── TAB 8: PARTNERSHIPS ──────────────────────────────────────────────────────
with tabs[7]:
    st.markdown(f"""
    <div class="section">
      <div class="section-kicker">Support Needed</div>
      <div class="section-title">Partnership opportunities</div>
      <div class="section-body">
        ENGAGE 2.0 needs partners at every level — from hardware to human capital.
        Here is where your support creates the greatest leverage.
      </div>
    </div>
    """, unsafe_allow_html=True)

    partners = [
        (
            "Corporate CSR & tech sector", "Most strategic fit",
            "Google · Microsoft · Safaricom · IBM · AWS · local telcos",
            PURPLE, PURPLE_L, PURPLE_D,
            "Fund hardware per centre · Provide internet connectivity · Offer internship & remote job placements · Co-brand the innovation incubator",
        ),
        (
            "Bilateral & multilateral funders", "High impact",
            "USAID · UK FCDO · GIZ · World Bank · Gates Foundation",
            TEAL, TEAL_L, TEAL_D,
            "Cover stipends & salaries at scale · Fund 5 new regional centres · Support disability-inclusive content",
        ),
        (
            "Academic & research partners", "Strong fit",
            "NIH Fogarty · Wellcome Trust · African Academy of Sciences",
            CORAL, CORAL_L, CORAL_D,
            "Fund curriculum R&D · Develop online modules · Publish programme impact for global replication",
        ),
        (
            "Revenue-generating models", "Complementary",
            "Self-sponsored cohorts · Curriculum licensing",
            AMBER, AMBER_L, AMBER,
            "Fee-paying module cross-subsidises scholarship places · Licensing curriculum generates operational revenue",
        ),
    ]

    for title, badge, orgs, color, bg, fg, items in partners:
        st.markdown(
            f'<div class="partner-card" style="border-left:4px solid {color};">'
            f'<div class="partner-header">'
            f'<div><div class="partner-title">{title}</div>'
            f'<div class="partner-org">{orgs}</div></div>'
            f'<div class="partner-badge" style="background:{bg};color:{fg};">{badge}</div>'
            f'</div>'
            f'<div class="partner-items">{items}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    # One-centre requirements
    st.markdown(f"""
    <div style="background:{GRAY_L};border-radius:14px;padding:24px 28px;margin:0 0 40px;">
      <div style="font-family:'Sora',sans-serif;font-size:11px;font-weight:700;
           letter-spacing:0.12em;text-transform:uppercase;color:{GRAY_MID};margin-bottom:14px;">
        What it takes to open one centre
      </div>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;">
        {''.join([
            f'<div style="background:white;border-radius:10px;padding:12px 14px;">'
            f'<div style="font-weight:600;color:{PURPLE_D};font-size:14px;">{n}</div>'
            f'<div style="font-size:12px;color:{GRAY_MID};margin-top:2px;">{d}</div></div>'
            for n, d in [
                ("25", "Desktop computers"),
                ("2", "Laptops"),
                ("1", "Projector"),
                ("1", "Internet connection"),
                ("1", "Training room"),
                ("1+3", "Coordinator + Faculty"),
            ]
        ])}
      </div>
    </div>
    """.format(GRAY_L=GRAY_L, GRAY_MID=GRAY_MID, PURPLE_D=PURPLE_D, PURPLE=PURPLE),
    unsafe_allow_html=True)

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# CTA
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown(f"""
<div class="cta-box">
  <div class="cta-title">Partner with ENGAGE 2.0</div>
  <div class="cta-body">
    Help unlock Africa's AI potential — one girl, one dataset, one discovery at a time.<br>
    <strong>University of Nairobi Institute of Tropical and Infectious Diseases</strong>
  </div>
</div>
""", unsafe_allow_html=True)
