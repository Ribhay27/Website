import streamlit as st

st.set_page_config(
    page_title="Ribhay Singh — Data Science Graduate",
    page_icon="⬡",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400&family=Fraunces:ital,wght@0,300;0,700;1,300;1,700&family=IBM+Plex+Mono:wght@300;400;500&display=swap');

/* ══════════════════════════════════
   DESIGN TOKENS
══════════════════════════════════ */
:root {
  --ink:        #0d0d0d;
  --ink-2:      #141414;
  --ink-3:      #1c1c1c;
  --ink-4:      #242424;
  --rule:       rgba(255,255,255,0.07);
  --rule-2:     rgba(255,255,255,0.12);
  --rule-3:     rgba(255,255,255,0.20);

  /* Signature: warm slate-blue */
  --accent:     #6C8EBF;
  --accent-2:   #8AAAD4;
  --accent-3:   #B3C8E8;
  --accent-dim: rgba(108,142,191,0.12);
  --accent-dim2:rgba(108,142,191,0.20);

  /* Supporting */
  --amber:      #C49A3C;
  --amber-dim:  rgba(196,154,60,0.10);
  --teal:       #3D9E8C;
  --teal-dim:   rgba(61,158,140,0.10);
  --rose:       #B05C6E;

  --text:       #E8E6E1;
  --text-2:     #A8A49E;
  --text-3:     #6A6661;
  --text-4:     #3E3B38;

  --serif:      'Fraunces', Georgia, serif;
  --sans:       'Inter', system-ui, sans-serif;
  --mono:       'IBM Plex Mono', 'Courier New', monospace;
}

/* ══════════════════════════════════
   GLOBAL RESET
══════════════════════════════════ */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body, [class*="css"], .stApp { font-family: var(--sans) !important; }
.stApp, .main { background: var(--ink) !important; }
.main .block-container {
  max-width: 860px !important;
  padding: 0 2.5rem 8rem !important;
  margin: 0 auto !important;
}
#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
[data-testid="collapsedControl"] {
  display: none !important;
}
a { text-decoration: none; color: inherit; }
* { -webkit-font-smoothing: antialiased; }

/* ══════════════════════════════════
   TOP ACCENT STRIPE
══════════════════════════════════ */
.stripe {
  height: 3px;
  background: linear-gradient(90deg, var(--accent) 0%, var(--teal) 50%, var(--amber) 100%);
  margin-bottom: 0;
}

/* ══════════════════════════════════
   NAVIGATION
══════════════════════════════════ */
.nav {
  display: flex; justify-content: space-between; align-items: center;
  padding: 1.5rem 0;
  border-bottom: 1px solid var(--rule);
  margin-bottom: 4rem;
}
.nav-id {
  display: flex; align-items: center; gap: 10px;
}
.nav-dot {
  width: 8px; height: 8px; border-radius: 50%;
  background: var(--accent); box-shadow: 0 0 8px var(--accent);
  animation: glow 3s ease-in-out infinite;
}
@keyframes glow { 0%,100%{opacity:1;box-shadow:0 0 8px var(--accent)} 50%{opacity:.5;box-shadow:0 0 3px var(--accent)} }
.nav-name {
  font-family: var(--sans); font-size: 14px; font-weight: 600;
  color: var(--text); letter-spacing: -0.01em;
}
.nav-links { display: flex; gap: 2rem; }
.nav-links a {
  font-family: var(--mono); font-size: 11px; font-weight: 400;
  color: var(--text-3); letter-spacing: 0.05em;
  transition: color .2s;
}
.nav-links a:hover { color: var(--accent-2); }

/* ══════════════════════════════════
   HERO
══════════════════════════════════ */
.hero { padding: 2rem 0 4.5rem; border-bottom: 1px solid var(--rule); margin-bottom: 4.5rem; }

.hero-kicker {
  font-family: var(--mono); font-size: 11px; font-weight: 400;
  color: var(--accent); letter-spacing: 0.14em; text-transform: uppercase;
  margin-bottom: 1.75rem;
  display: flex; align-items: center; gap: 10px;
}
.hero-kicker::before { content:''; display:block; width:24px; height:1px; background:var(--accent); opacity:.6; }

.hero-h1 {
  font-family: var(--serif);
  font-size: clamp(52px, 7vw, 76px);
  font-weight: 300;
  font-style: italic;
  line-height: 1.05;
  letter-spacing: -0.02em;
  color: var(--text);
  margin-bottom: 0.2rem;
}
.hero-h1 b {
  font-style: normal; font-weight: 700;
  color: var(--text); display: block;
}
.hero-h1 em {
  color: var(--accent-2);
}

.hero-rule { width: 48px; height: 2px; background: var(--accent); margin: 1.75rem 0; opacity: .7; }

.hero-row { display: grid; grid-template-columns: 1fr auto; gap: 3rem; align-items: end; }

.hero-bio {
  font-size: 16px; font-weight: 300; color: var(--text-2);
  line-height: 1.85; max-width: 480px;
}
.hero-bio strong { color: var(--text); font-weight: 500; }

.hero-actions { display: flex; flex-direction: column; gap: 0.75rem; align-items: flex-start; }
.cta-primary {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 12px 28px;
  background: var(--accent) !important; color: #0d0d0d !important;
  font-family: var(--mono); font-size: 11px; font-weight: 700;
  letter-spacing: 0.1em; text-transform: uppercase;
  transition: background .2s, transform .2s;
  width: fit-content;
}
.cta-primary:hover { background: var(--accent-2) !important; color: #0d0d0d !important; transform: translateY(-1px); }
a.cta-primary, a.cta-primary:visited, a.cta-primary:hover { color: #0d0d0d !important; }
.cta-row { display: flex; gap: 0.6rem; }
.cta-ghost {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 10px 18px;
  background: transparent; color: var(--text-2);
  font-family: var(--mono); font-size: 11px;
  letter-spacing: 0.08em; text-transform: uppercase;
  border: 1px solid var(--rule-2);
  transition: all .2s;
}
.cta-ghost:hover { border-color: var(--accent); color: var(--accent-2); }

/* ══════════════════════════════════
   SECTION LABELS
══════════════════════════════════ */
.sec-label {
  display: flex; align-items: center; gap: 1rem;
  margin-bottom: 2rem;
}
.sec-num { font-family: var(--mono); font-size: 10px; color: var(--accent); letter-spacing: 0.18em; }
.sec-name {
  font-family: var(--serif); font-style: italic;
  font-size: 30px; font-weight: 300; color: var(--text);
  letter-spacing: -0.01em;
}
.sec-line { flex:1; height:1px; background:var(--rule); }

.s-wrap { margin-bottom: 4.5rem; }

/* ══════════════════════════════════
   EXPERIENCE
══════════════════════════════════ */
.xp-card {
  background: var(--ink-2);
  border: 1px solid var(--rule);
  border-left: 2px solid var(--accent);
  padding: 2rem 2.25rem;
  transition: border-color .25s, background .25s;
  position: relative;
}
.xp-card:hover { background: var(--ink-3); border-color: var(--rule-2); border-left-color: var(--accent); }

.xp-top {
  display: flex; justify-content: space-between;
  align-items: flex-start; gap: 2rem; margin-bottom: 1.5rem;
}
.xp-role {
  font-family: var(--serif); font-style: italic;
  font-size: 22px; font-weight: 300; color: var(--text);
  margin-bottom: 4px;
}
.xp-role b { font-style: normal; font-weight: 700; }
.xp-where {
  font-family: var(--mono); font-size: 10px; font-weight: 400;
  color: var(--accent); letter-spacing: 0.12em; text-transform: uppercase;
}
.xp-when {
  font-family: var(--mono); font-size: 10px; color: var(--text-3);
  white-space: nowrap; border: 1px solid var(--rule-2);
  padding: 5px 12px; flex-shrink: 0; letter-spacing: 0.06em;
}

.xp-list { list-style: none; }
.xp-list li {
  font-size: 14px; font-weight: 300; color: var(--text-2);
  line-height: 1.8; padding: 5px 0 5px 1.5rem; position: relative;
  border-bottom: 1px solid rgba(255,255,255,0.025);
}
.xp-list li:last-child { border-bottom: none; }
.xp-list li::before {
  content:''; position: absolute; left: 0; top: 13px;
  width: 5px; height: 1px; background: var(--accent); opacity: .7;
}
.xp-list li b { color: var(--accent-3); font-weight: 500; }

/* ══════════════════════════════════
   EDUCATION
══════════════════════════════════ */
.edu-card {
  background: var(--ink-2); border: 1px solid var(--rule);
  padding: 2rem 2.25rem;
  display: grid; grid-template-columns: 1fr auto;
  gap: 2rem; align-items: center;
  position: relative; overflow: hidden;
  transition: background .25s;
}
.edu-card:hover { background: var(--ink-3); }
.edu-card::after {
  content: 'ASU';
  position: absolute; right: 1.5rem; bottom: -1rem;
  font-family: var(--serif); font-size: 100px; font-weight: 700; font-style: italic;
  color: rgba(108,142,191,0.04); pointer-events: none; line-height: 1;
  letter-spacing: -0.04em;
}
.edu-school {
  font-family: var(--serif); font-style: italic;
  font-size: 24px; font-weight: 300; color: var(--text);
  margin-bottom: 4px;
}
.edu-school b { font-style: normal; font-weight: 700; }
.edu-degree {
  font-size: 13px; font-weight: 300; color: var(--text-2);
  margin-bottom: 1.25rem; letter-spacing: 0.01em;
}
.edu-honor {
  display: inline-flex; align-items: center; gap: 7px;
  font-family: var(--mono); font-size: 10px; font-weight: 500;
  color: var(--amber); letter-spacing: 0.1em; text-transform: uppercase;
  background: var(--amber-dim); border: 1px solid rgba(196,154,60,.2);
  padding: 6px 14px;
}
.edu-year {
  text-align: right;
}
.edu-year-num {
  font-family: var(--serif); font-size: 48px; font-weight: 300; font-style: italic;
  color: var(--accent); line-height: 1;
}
.edu-year-sub {
  font-family: var(--mono); font-size: 9px; color: var(--text-3);
  letter-spacing: 0.15em; text-transform: uppercase; margin-top: 4px;
}

/* ══════════════════════════════════
   PROJECTS
══════════════════════════════════ */
.proj-mosaic {
  display: grid; grid-template-columns: 1fr 1fr;
  border: 1px solid var(--rule);
  margin-bottom: 0;
}
.proj-mosaic + .proj-mosaic { border-top: none; }

.proj-tile {
  padding: 1.75rem 2rem 2rem;
  background: var(--ink-2);
  border-right: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
  position: relative; overflow: hidden;
  transition: background .25s;
}
.proj-tile:nth-child(even) { border-right: none; }
.proj-mosaic:last-child .proj-tile { border-bottom: none; }
.proj-tile:hover { background: var(--ink-3); }

/* shimmer line on hover */
.proj-tile::after {
  content:''; position:absolute; top:0; left:0; right:0; height:1px;
  background: linear-gradient(90deg, transparent, var(--accent), transparent);
  opacity:0; transition: opacity .35s;
}
.proj-tile:hover::after { opacity: 1; }

/* ghost number */
.proj-tile::before {
  content: attr(data-n);
  position: absolute; right: 1.25rem; bottom: 0.5rem;
  font-family: var(--serif); font-size: 80px; font-weight: 700; font-style: italic;
  color: rgba(255,255,255,0.018); line-height: 1; pointer-events: none;
}

.proj-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 1rem; }
.proj-idx {
  font-family: var(--mono); font-size: 9px; color: var(--text-4);
  letter-spacing: 0.18em; text-transform: uppercase;
}
.proj-gh {
  font-family: var(--mono); font-size: 9px; color: var(--accent);
  letter-spacing: 0.1em; text-transform: uppercase;
  border: 1px solid rgba(108,142,191,0.25); padding: 4px 10px;
  transition: all .2s;
}
.proj-gh:hover { background: var(--accent-dim2); border-color: var(--accent-2); color: var(--accent-2); }

.proj-name {
  font-family: var(--serif); font-style: italic;
  font-size: 18px; font-weight: 300; color: var(--text);
  line-height: 1.3; margin-bottom: 0.65rem;
}
.proj-name b { font-style: normal; font-weight: 700; }
.proj-body {
  font-size: 13px; font-weight: 300; color: var(--text-3);
  line-height: 1.75; margin-bottom: 1rem;
}
.proj-stat {
  font-family: var(--mono); font-size: 10px; color: var(--teal);
  letter-spacing: 0.06em; margin-bottom: 1rem;
  display: flex; align-items: center; gap: 6px;
}
.proj-stat::before { content:'↳'; }

/* ══════════════════════════════════
   TAGS / BADGES
══════════════════════════════════ */
.tags { display: flex; flex-wrap: wrap; gap: 5px; }
.tag {
  font-family: var(--mono); font-size: 9px; font-weight: 400;
  padding: 3px 9px; border: 1px solid; letter-spacing: 0.04em;
  transition: all .15s;
}
.tag-a { background: var(--accent-dim); color: var(--accent-2); border-color: rgba(108,142,191,0.22); }
.tag-t { background: var(--teal-dim); color: #5bbfad; border-color: rgba(61,158,140,0.22); }
.tag-n { background: rgba(255,255,255,0.03); color: var(--text-2); border-color: var(--rule-2); }

/* ══════════════════════════════════
   SKILLS — TERMINAL
══════════════════════════════════ */
.terminal {
  background: var(--ink-2); border: 1px solid var(--rule);
  overflow: hidden;
}
.term-titlebar {
  background: var(--ink-3); border-bottom: 1px solid var(--rule);
  padding: 10px 16px; display: flex; align-items: center; gap: 8px;
}
.tdot { width: 11px; height: 11px; border-radius: 50%; }
.tdot-r { background: #E8685A; }
.tdot-y { background: #C49A3C; }
.tdot-g { background: #3D9E8C; }
.tfile {
  font-family: var(--mono); font-size: 10px; color: var(--text-3);
  margin-left: 10px; letter-spacing: 0.1em;
}
.term-body {
  padding: 2rem 2.25rem;
  display: grid; grid-template-columns: repeat(3, 1fr);
  gap: 0;
}
.tcol {
  padding-right: 2.5rem; border-right: 1px solid var(--rule);
  margin-right: 2.5rem;
}
.tcol:last-child { border-right: none; margin-right: 0; padding-right: 0; }
.tgroup { margin-bottom: 1.75rem; }
.tgroup:last-child { margin-bottom: 0; }
.tkey {
  font-family: var(--mono); font-size: 10px; color: var(--accent);
  letter-spacing: 0.1em; margin-bottom: 0.6rem;
  display: flex; align-items: center; gap: 6px;
}
.tkey::before { content:'$'; color: var(--teal); }
.tval {
  font-family: var(--mono); font-size: 11px; color: var(--text-3);
  line-height: 2;
}
.tval em { color: var(--text-2); font-style: normal; }
.tcert {
  font-family: var(--mono); font-size: 10px; color: var(--text-3);
  line-height: 2; padding-left: 1rem; position: relative;
}
.tcert::before { content:'✓'; position:absolute; left:0; color:var(--teal); }

/* ══════════════════════════════════
   CONTACT
══════════════════════════════════ */
.contact-grid {
  display: grid; grid-template-columns: 1fr 1fr;
  gap: 1px; background: var(--rule);
}
.contact-cell {
  background: var(--ink-2); padding: 1.75rem 2rem;
  display: flex; align-items: center; gap: 1.25rem;
  text-decoration: none; transition: background .2s;
}
.contact-cell:hover { background: var(--ink-3); }
.contact-icon {
  width: 40px; height: 40px;
  background: var(--accent-dim); border: 1px solid rgba(108,142,191,0.2);
  display: flex; align-items: center; justify-content: center;
  font-family: var(--serif); font-size: 20px; color: var(--accent);
  flex-shrink: 0; font-style: italic; font-weight: 700;
}
.contact-label {
  font-family: var(--mono); font-size: 9px; color: var(--accent-2);
  letter-spacing: 0.15em; text-transform: uppercase; margin-bottom: 4px;
}
.contact-value {
  font-family: var(--sans); font-size: 13px; font-weight: 500; color: #E8E6E1;
}

/* ══════════════════════════════════
   FOOTER
══════════════════════════════════ */
.site-footer {
  margin-top: 5rem; padding-top: 2rem;
  border-top: 1px solid var(--rule);
  display: flex; justify-content: space-between; align-items: center;
}
.footer-l {
  font-family: var(--serif); font-style: italic;
  font-size: 15px; color: var(--text-3);
}
.footer-r {
  font-family: var(--mono); font-size: 9px; color: var(--text-4);
  letter-spacing: 0.12em; text-align: right; line-height: 1.9;
}

/* ══════════════════════════════════
   DIVIDER
══════════════════════════════════ */
.rule { border: none; border-top: 1px solid var(--rule); margin: 0; }

</style>
""", unsafe_allow_html=True)

# ────────────────────────────────────────
# TOP STRIPE + NAV
# ────────────────────────────────────────
st.markdown("""
<div class="stripe"></div>
<nav class="nav">
  <div class="nav-id">
    <span class="nav-dot"></span>
    <span class="nav-name">Ribhay Singh</span>
  </div>
  <div class="nav-links">
    <a href="#experience">Experience</a>
    <a href="#education">Education</a>
    <a href="#projects">Projects</a>
    <a href="#skills">Skills</a>
    <a href="#contact">Contact</a>
  </div>
</nav>
""", unsafe_allow_html=True)

# ────────────────────────────────────────
# HERO
# ────────────────────────────────────────
st.markdown("""
<section class="hero">
  <div class="hero-kicker">Data & Software Engineering · ASU Graduate</div>
  <h1 class="hero-h1">
    <em>Building</em>
    <b>Intelligent</b>
    <em>Systems.</em>
  </h1>
  <div class="hero-rule"></div>
  <div class="hero-row">
    <p class="hero-bio">
      Data Science graduate from <strong>Arizona State University</strong> — open to roles across
      data analytics, data engineering, software engineering, and machine learning.
      Real-world production experience shipping ETL systems at <strong>Initialyze</strong>,
      with a portfolio spanning NLP, predictive modeling, and full-stack analytics platforms.
    </p>
    <div class="hero-actions">
      <a class="cta-primary" href="mailto:singhribhay@gmail.com" style="color:#0d0d0d !important; text-decoration:none !important;">Get in touch →</a>
      <div class="cta-row">
        <a class="cta-ghost" href="https://github.com/Ribhay27" target="_blank">GitHub ↗</a>
        <a class="cta-ghost" href="https://www.linkedin.com/in/ribhaysingh/" target="_blank">LinkedIn ↗</a>
      </div>
    </div>
  </div>
</section>
""", unsafe_allow_html=True)

# ────────────────────────────────────────
# EXPERIENCE
# ────────────────────────────────────────
st.markdown('<div id="experience" class="s-wrap">', unsafe_allow_html=True)
st.markdown("""
<div class="sec-label">
  <span class="sec-num">01</span>
  <span class="sec-name">Experience</span>
  <span class="sec-line"></span>
</div>

<div class="xp-card">
  <div class="xp-top">
    <div>
      <div class="xp-role"><b>Software Engineer</b> Intern</div>
      <div class="xp-where">Initialyze · Data Engineering & Analytics · SF Bay Area</div>
    </div>
    <div class="xp-when">May – Aug 2024</div>
  </div>
  <ul class="xp-list">
    <li>Led data ingestion project integrating internal web services into Adobe Experience Platform via Dataflow UI and REST APIs — improving integration throughput by <b>20%</b>.</li>
    <li>Architected scalable ETL pipelines in <b>Databricks</b> notebooks, reducing processing time and improving validation accuracy for large distributed datasets.</li>
    <li>Engineered SQL profiling and validation queries across <b>35 tables</b> using MySQL and AEP Query Service, enhancing reporting fidelity and downstream data integrity.</li>
    <li>Contributed to enterprise schema design and <b>data governance</b> processes within AEP — enabling scalable, audit-ready data solutions across the platform.</li>
  </ul>
  <div class="tags" style="margin-top:1.5rem;">
    <span class="tag tag-a">Adobe AEP</span>
    <span class="tag tag-a">Databricks</span>
    <span class="tag tag-a">ETL</span>
    <span class="tag tag-a">REST APIs</span>
    <span class="tag tag-n">MySQL</span>
    <span class="tag tag-n">Python</span>
    <span class="tag tag-n">SQL</span>
    <span class="tag tag-n">Data Governance</span>
  </div>
</div>
</div>
""", unsafe_allow_html=True)

# ────────────────────────────────────────
# EDUCATION
# ────────────────────────────────────────
st.markdown('<div id="education" class="s-wrap">', unsafe_allow_html=True)
st.markdown("""
<div class="sec-label">
  <span class="sec-num">02</span>
  <span class="sec-name">Education</span>
  <span class="sec-line"></span>
</div>

<div class="edu-card">
  <div>
    <div class="edu-school"><b>Arizona State</b> University</div>
    <div class="edu-degree">B.S. in Data Science &nbsp;·&nbsp; Computer Science Track &nbsp;·&nbsp; Tempe, AZ</div>
    <div class="edu-honor">★ &nbsp;Dean's List &nbsp;—&nbsp; Fall 2024 · Spring 2025 · Fall 2025</div>
  </div>
  <div class="edu-year">
    <div class="edu-year-num">✓</div>
    <div class="edu-year-sub">Graduated 2025</div>
  </div>
</div>
</div>
""", unsafe_allow_html=True)

# ────────────────────────────────────────
# PROJECTS
# ────────────────────────────────────────
st.markdown('<div id="projects" class="s-wrap">', unsafe_allow_html=True)
st.markdown("""
<div class="sec-label">
  <span class="sec-num">03</span>
  <span class="sec-name">Selected Projects</span>
  <span class="sec-line"></span>
</div>

<div class="proj-mosaic">
  <div class="proj-tile" data-n="1">
    <div class="proj-header">
      <span class="proj-idx">01 / 04</span>
      <a class="proj-gh" href="https://github.com/Ribhay27/hirelens" target="_blank">⌥ GitHub ↗</a>
    </div>
    <div class="proj-name"><b>HireLens</b> — Job Market Intelligence</div>
    <div class="proj-body">End-to-end platform scraping Indeed, processing 2,000+ postings through a custom NLP pipeline with spaCy and a 100-skill taxonomy. Results stored in PostgreSQL via SQLAlchemy.</div>
    <div class="proj-stat">5 analytical views · live Plotly dashboards</div>
    <div class="tags">
      <span class="tag tag-t">NLP</span><span class="tag tag-t">spaCy</span>
      <span class="tag tag-n">PostgreSQL</span><span class="tag tag-n">Streamlit</span><span class="tag tag-n">Plotly</span>
    </div>
  </div>

  <div class="proj-tile" data-n="2">
    <div class="proj-header">
      <span class="proj-idx">02 / 04</span>
      <a class="proj-gh" href="https://github.com/Ribhay27/SBA" target="_blank">⌥ GitHub ↗</a>
    </div>
    <div class="proj-name"><b>SBA</b> Loan Default Prediction</div>
    <div class="proj-body">Predictive modeling system forecasting loan repayment across 1.2M SBA 7(a) records. Extensive feature engineering with XGBoost, CatBoost, Random Forest &amp; Logistic Regression.</div>
    <div class="proj-stat">Feature importance · explainability-first design</div>
    <div class="tags">
      <span class="tag tag-t">XGBoost</span><span class="tag tag-t">CatBoost</span>
      <span class="tag tag-n">scikit-learn</span><span class="tag tag-n">pandas</span><span class="tag tag-n">Tableau</span>
    </div>
  </div>
</div>

<div class="proj-mosaic">
  <div class="proj-tile" data-n="3">
    <div class="proj-header">
      <span class="proj-idx">03 / 04</span>
      <a class="proj-gh" href="https://github.com/Ribhay27/FitPro" target="_blank">⌥ GitHub ↗</a>
    </div>
    <div class="proj-name"><b>FitPro</b> — Fitness Analytics Platform</div>
    <div class="proj-body">Full-stack fitness platform with ML calorie burn prediction via XGBoost and Random Forest. Real-time PostgreSQL + Databricks ingestion pipeline with goal tracking.</div>
    <div class="proj-stat">80% R² accuracy · Streamlit + Tableau dashboards</div>
    <div class="tags">
      <span class="tag tag-t">Databricks</span><span class="tag tag-t">XGBoost</span>
      <span class="tag tag-n">PostgreSQL</span><span class="tag tag-n">Streamlit</span><span class="tag tag-n">Tableau</span>
    </div>
  </div>

  <div class="proj-tile" data-n="4">
    <div class="proj-header">
      <span class="proj-idx">04 / 04</span>
      <a class="proj-gh" href="https://github.com/Ribhay27/EchoMind" target="_blank">⌥ GitHub ↗</a>
    </div>
    <div class="proj-name"><b>EchoMind</b> AI — Mental Health Journaling</div>
    <div class="proj-body">LLM-powered journaling tool using GPT-3.5 for entry summarisation and sentiment analysis. FastAPI REST backend, SQLite persistence, Streamlit frontend.</div>
    <div class="proj-stat">90% sentiment accuracy · 100+ entries processed</div>
    <div class="tags">
      <span class="tag tag-t">GPT-3.5</span><span class="tag tag-t">FastAPI</span>
      <span class="tag tag-n">PostgreSQL</span><span class="tag tag-n">Streamlit</span><span class="tag tag-n">REST API</span>
    </div>
  </div>
</div>
</div>
""", unsafe_allow_html=True)

# ────────────────────────────────────────
# SKILLS
# ────────────────────────────────────────
st.markdown('<div id="skills" class="s-wrap">', unsafe_allow_html=True)
st.markdown("""
<div class="sec-label">
  <span class="sec-num">04</span>
  <span class="sec-name">Technical Skills</span>
  <span class="sec-line"></span>
</div>

<div class="terminal">
  <div class="term-titlebar">
    <span class="tdot tdot-r"></span>
    <span class="tdot tdot-y"></span>
    <span class="tdot tdot-g"></span>
    <span class="tfile">ribhay@mbp ~ / skills.json</span>
  </div>
  <div class="term-body">
    <div class="tcol">
      <div class="tgroup">
        <div class="tkey">languages</div>
        <div class="tval">
          <em>Python</em> · R<br>
          <em>Scala</em> · SQL<br>
          <em>Java</em> · C++<br>
          HTML / CSS / JS
        </div>
      </div>
      <div class="tgroup">
        <div class="tkey">ml_stack</div>
        <div class="tval">
          <em>scikit-learn</em><br>
          <em>PyTorch</em> · TensorFlow<br>
          <em>XGBoost</em> · CatBoost<br>
          spaCy · NLTK
        </div>
      </div>
    </div>
    <div class="tcol">
      <div class="tgroup">
        <div class="tkey">data_engineering</div>
        <div class="tval">
          <em>Databricks</em> · Spark<br>
          <em>pandas</em> · NumPy<br>
          <em>PostgreSQL</em> · MySQL<br>
          ETL Pipelines<br>
          Adobe AEP
        </div>
      </div>
      <div class="tgroup">
        <div class="tkey">web_and_api</div>
        <div class="tval">
          <em>FastAPI</em> · Flask<br>
          <em>Streamlit</em><br>
          REST APIs<br>
          SQLAlchemy
        </div>
      </div>
    </div>
    <div class="tcol">
      <div class="tgroup">
        <div class="tkey">specialisms</div>
        <div class="tval">
          <em>Predictive Modeling</em><br>
          <em>NLP</em> · EDA<br>
          Feature Engineering<br>
          A/B Testing<br>
          Statistics<br>
          Data Governance
        </div>
      </div>
      <div class="tgroup">
        <div class="tkey">certifications</div>
        <div class="tcert">Complete Data Science Bootcamp</div>
        <div class="tcert">Complete SQL Bootcamp</div>
        <div class="tcert">HTML / CSS / JS / React</div>
        <div class="tcert">Adobe AEM Masterclass</div>
        <div class="tcert">Databricks Fundamentals</div>
      </div>
    </div>
  </div>
</div>
</div>
""", unsafe_allow_html=True)

# ────────────────────────────────────────
# CONTACT
# ────────────────────────────────────────
st.markdown('<div id="contact" class="s-wrap">', unsafe_allow_html=True)
st.markdown("""
<div class="sec-label">
  <span class="sec-num">05</span>
  <span class="sec-name">Get in Touch</span>
  <span class="sec-line"></span>
</div>

<div class="contact-grid">
  <a class="contact-cell" href="mailto:singhribhay@gmail.com">
    <div class="contact-icon">@</div>
    <div>
      <div class="contact-label">Email</div>
      <div class="contact-value">singhribhay@gmail.com</div>
    </div>
  </a>
  <a class="contact-cell" href="tel:+19253150834">
    <div class="contact-icon">☏</div>
    <div>
      <div class="contact-label">Phone</div>
      <div class="contact-value">+1 925-315-0834</div>
    </div>
  </a>
  <a class="contact-cell" href="https://www.linkedin.com/in/ribhaysingh/" target="_blank">
    <div class="contact-icon">in</div>
    <div>
      <div class="contact-label">LinkedIn</div>
      <div class="contact-value">linkedin.com/in/ribhaysingh</div>
    </div>
  </a>
  <a class="contact-cell" href="https://github.com/Ribhay27" target="_blank">
    <div class="contact-icon">gh</div>
    <div>
      <div class="contact-label">GitHub</div>
      <div class="contact-value">github.com/Ribhay27</div>
    </div>
  </a>
</div>
</div>
""", unsafe_allow_html=True)

# ────────────────────────────────────────
# FOOTER
# ────────────────────────────────────────
st.markdown("""
<div class="site-footer">
  <div class="footer-l">Ribhay Singh</div>
  <div class="footer-r">Built with Streamlit<br>Portfolio © 2025</div>
</div>
""", unsafe_allow_html=True)
