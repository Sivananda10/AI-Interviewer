import streamlit as st


def go_to_dashboard() -> None:
    if st.session_state.get("authenticated") or st.session_state.get("demo_mode"):
        st.query_params["view"] = "dashboard"
    else:
        st.query_params["view"] = "login"
    st.rerun()


LANDING_CSS = """
<style>
:root {
    --blue: #2563EB;
    --blue-dark: #1D4ED8;
    --navy: #0F172A;
    --text: #1E293B;
    --muted: #64748B;
    --border: #E2E8F0;
    --soft-blue: #EFF6FF;
}

html {
    scroll-behavior: smooth;
}

[data-testid="stAppViewContainer"] {
    background: #FFFFFF;
}

[data-testid="stHeader"] {
    background: rgba(255, 255, 255, 0.96);
}

.main .block-container {
    width: 100%;
    max-width: none;
    padding: 0 2.5rem 3rem;
    padding-bottom: 3rem;
}

.landing-header {
    position: sticky;
    top: 0;
    z-index: 100;
    width: 100%;
    margin: 0;
    padding: 0.8rem 0;
    background: rgba(255, 255, 255, 0.96);
    border-bottom: 1px solid var(--border);
    backdrop-filter: blur(10px);
}

.landing-logo {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    color: var(--navy);
    text-decoration: none;
    font-size: 1.12rem;
    font-weight: 800;
}

.logo-mark {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 36px;
    height: 36px;
    border-radius: 10px;
    background: var(--blue);
    color: #FFFFFF;
    box-shadow: 0 8px 18px rgba(37, 99, 235, 0.18);
}

.landing-nav a {
    color: var(--muted);
    text-decoration: none;
    font-size: 0.92rem;
    font-weight: 650;
    margin: 0 0.65rem;
}

.landing-nav a:hover {
    color: var(--blue);
}

.section-anchor {
    scroll-margin-top: 90px;
}

.hero-section {
    padding: 5.5rem 0 4.5rem;
}

.eyebrow {
    display: inline-flex;
    align-items: center;
    border: 1px solid #BFDBFE;
    border-radius: 999px;
    background: #F8FAFF;
    color: #1D4ED8;
    padding: 0.42rem 0.72rem;
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 0.02em;
}

.hero-title {
    max-width: 620px;
    margin: 1.15rem 0 1rem;
    color: var(--navy);
    font-size: clamp(2.6rem, 5vw, 4.25rem);
    line-height: 1.05;
    letter-spacing: -0.045em;
}

.hero-title span {
    color: var(--blue);
}

.hero-copy {
    max-width: 590px;
    color: var(--muted);
    font-size: 1.08rem;
    line-height: 1.75;
}

.trust-row {
    display: flex;
    flex-wrap: wrap;
    gap: 1.1rem;
    margin-top: 1.35rem;
    color: var(--muted);
    font-size: 0.82rem;
    font-weight: 700;
}

.trust-row span {
    display: inline-flex;
    align-items: center;
    gap: 0.42rem;
}

.trust-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--blue);
}

.preview-shell {
    border: 1px solid var(--border);
    border-radius: 20px;
    background: #FFFFFF;
    box-shadow: 0 24px 60px rgba(15, 23, 42, 0.12);
    padding: 0.85rem;
}

.preview-topbar {
    display: flex;
    align-items: center;
    gap: 0.35rem;
    height: 32px;
    border-bottom: 1px solid #EDF2F7;
    color: var(--muted);
    font-size: 0.75rem;
}

.preview-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #CBD5E1;
}

.preview-body {
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 0.7rem;
    padding-top: 0.75rem;
}

.preview-card,
.preview-side {
    border: 1px solid #E8EEF6;
    border-radius: 14px;
    background: #FFFFFF;
}

.preview-card {
    min-height: 330px;
    padding: 1rem;
}

.avatar-preview {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid #EDF2F7;
}

.avatar-face {
    display: grid;
    place-items: center;
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: #DBEAFE;
    color: #1D4ED8;
    font-size: 0.75rem;
    font-weight: 900;
}

.preview-card h4,
.preview-side h4 {
    margin: 0.2rem 0;
    color: var(--navy);
    font-size: 0.88rem;
}

.preview-role {
    color: var(--muted);
    font-size: 0.72rem;
}

.progress-track {
    height: 5px;
    margin: 1rem 0 0.9rem;
    border-radius: 999px;
    background: #E9EEF6;
    overflow: hidden;
}

.progress-track div {
    width: 62%;
    height: 100%;
    border-radius: 999px;
    background: var(--blue);
}

.preview-question {
    min-height: 118px;
    border-radius: 12px;
    background: var(--soft-blue);
    padding: 0.9rem;
    color: var(--text);
    font-size: 0.83rem;
    line-height: 1.55;
}

.preview-question strong {
    display: block;
    margin-bottom: 0.35rem;
    color: var(--navy);
}

.mode-pills {
    display: flex;
    gap: 0.4rem;
    margin-top: 0.7rem;
}

.mode-pills span {
    border: 1px solid #DDE7F5;
    border-radius: 999px;
    padding: 0.35rem 0.48rem;
    color: var(--muted);
    font-size: 0.68rem;
    font-weight: 750;
}

.preview-side {
    padding: 0.85rem;
}

.score-ring {
    display: grid;
    place-items: center;
    width: 92px;
    height: 92px;
    margin: 0.85rem auto;
    border: 9px solid #DBEAFE;
    border-top-color: var(--blue);
    border-right-color: var(--blue);
    border-radius: 50%;
    color: var(--navy);
    font-size: 1.28rem;
    font-weight: 850;
}

.preview-metrics {
    display: grid;
    gap: 0.55rem;
}

.preview-metric {
    border-radius: 9px;
    background: #F8FAFC;
    padding: 0.55rem;
}

.preview-metric span {
    display: block;
    color: var(--muted);
    font-size: 0.68rem;
}

.preview-metric strong {
    color: var(--navy);
    font-size: 0.78rem;
}

.value-strip {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    margin: 0 0 2.5rem;
    border: 1px solid var(--border);
    border-radius: 14px;
    background: #FFFFFF;
}

.value-item {
    padding: 1.15rem 1.25rem;
    border-right: 1px solid var(--border);
}

.value-item:last-child {
    border-right: none;
}

.value-item strong {
    display: block;
    color: var(--navy);
    font-size: 0.9rem;
}

.section-heading {
    max-width: 720px;
    margin: 0 auto 2.2rem;
    text-align: center;
}

.section-heading h2,
.cta-heading,
.why-heading {
    color: var(--navy);
    letter-spacing: -0.03em;
}

.section-heading h2 {
    margin: 0 0 0.65rem;
    font-size: clamp(1.8rem, 3vw, 2.55rem);
}

.section-heading p {
    margin: 0;
    color: var(--muted);
    line-height: 1.65;
}

.landing-section {
    padding: 4.8rem 0;
}

.feature-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
}

.feature-card {
    min-height: 230px;
    border: 1px solid var(--border);
    border-radius: 16px;
    background: #FFFFFF;
    padding: 1.25rem;
    transition: transform 160ms ease, border-color 160ms ease, box-shadow 160ms ease;
}

.feature-card:hover {
    transform: translateY(-3px);
    border-color: #C7D7F4;
    box-shadow: 0 16px 36px rgba(15, 23, 42, 0.08);
}

.feature-icon {
    display: grid;
    place-items: center;
    width: 42px;
    height: 42px;
    margin-bottom: 1.15rem;
    border-radius: 11px;
    background: var(--soft-blue);
    color: var(--blue);
}

.feature-card h3 {
    min-height: 44px;
    margin: 0 0 0.65rem;
    color: var(--navy);
    font-size: 1.02rem;
}

.feature-card p {
    margin: 0;
    color: var(--muted);
    font-size: 0.88rem;
    line-height: 1.65;
}

.steps-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1.1rem;
}

.step-item {
    position: relative;
}

.step-item:not(:last-child)::after {
    content: "";
    position: absolute;
    top: 22px;
    left: calc(50% + 34px);
    width: calc(100% - 68px);
    height: 1px;
    background: #C9D8ED;
}

.step-number {
    position: relative;
    z-index: 2;
    display: grid;
    place-items: center;
    width: 44px;
    height: 44px;
    margin-bottom: 1rem;
    border: 1px solid #BFDBFE;
    border-radius: 50%;
    background: #FFFFFF;
    color: var(--blue);
    font-size: 0.82rem;
    font-weight: 850;
}

.step-item h3 {
    margin: 0 0 0.55rem;
    color: var(--navy);
    font-size: 1rem;
}

.step-item p {
    margin: 0;
    color: var(--muted);
    font-size: 0.86rem;
    line-height: 1.65;
}

.mode-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1.2rem;
}

.mode-panel {
    border: 1px solid var(--border);
    border-radius: 18px;
    background: #FFFFFF;
    padding: 1.25rem;
}

.mode-preview {
    height: 220px;
    margin-bottom: 1.1rem;
    border-radius: 12px;
    background: #F6F9FE;
    border: 1px solid #E8EEF6;
    overflow: hidden;
}

.video-preview {
    display: grid;
    place-items: center;
    background:
        radial-gradient(circle at 50% 38%, #DBEAFE 0 17%, transparent 18%),
        linear-gradient(145deg, #EFF6FF, #F8FAFC);
}

.video-person {
    display: grid;
    place-items: center;
    width: 104px;
    height: 104px;
    border: 8px solid #FFFFFF;
    border-radius: 50%;
    background: #BFDBFE;
    color: #1E40AF;
    box-shadow: 0 16px 36px rgba(37, 99, 235, 0.16);
    font-weight: 850;
}

.chat-preview {
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    gap: 0.65rem;
    padding: 1.1rem;
}

.chat-bubble {
    max-width: 82%;
    border-radius: 12px;
    padding: 0.7rem 0.82rem;
    color: var(--text);
    font-size: 0.78rem;
    line-height: 1.45;
}

.chat-bubble.ai {
    align-self: flex-start;
    background: #FFFFFF;
    border: 1px solid var(--border);
}

.chat-bubble.user {
    align-self: flex-end;
    background: var(--blue);
    color: #FFFFFF;
}

.mode-panel h3 {
    margin: 0 0 0.6rem;
    color: var(--navy);
    font-size: 1.35rem;
}

.mode-panel p {
    min-height: 78px;
    margin: 0 0 0.9rem;
    color: var(--muted);
    line-height: 1.65;
}

.feature-labels {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
    margin-bottom: 1.1rem;
}

.feature-labels span {
    border-radius: 999px;
    background: var(--soft-blue);
    color: #315A9B;
    padding: 0.38rem 0.58rem;
    font-size: 0.72rem;
    font-weight: 750;
}

.scorecard-section {
    border-top: 1px solid #EEF2F7;
    border-bottom: 1px solid #EEF2F7;
    background: #F8FAFC;
}

.illustrative-label {
    display: inline-block;
    margin-bottom: 1rem;
    border-radius: 999px;
    background: #E8EEF8;
    color: #52627A;
    padding: 0.35rem 0.65rem;
    font-size: 0.72rem;
    font-weight: 750;
}

.dashboard-preview {
    display: grid;
    grid-template-columns: 0.9fr 1.25fr;
    gap: 1rem;
}

.score-main,
.answer-panel,
.skill-panel,
.project-panel {
    border: 1px solid var(--border);
    border-radius: 15px;
    background: #FFFFFF;
}

.score-main,
.answer-panel {
    padding: 1.25rem;
}

.score-main h3,
.answer-panel h3,
.skill-panel h3,
.project-panel h3 {
    margin: 0 0 0.9rem;
    color: var(--navy);
    font-size: 0.92rem;
}

.big-score {
    display: flex;
    align-items: baseline;
    gap: 0.25rem;
    color: var(--navy);
}

.big-score strong {
    font-size: 3.25rem;
    letter-spacing: -0.05em;
}

.big-score span {
    color: var(--muted);
    font-size: 1rem;
}

.score-bar {
    height: 8px;
    margin: 0.8rem 0;
    border-radius: 999px;
    background: #E7EDF6;
    overflow: hidden;
}

.score-bar div {
    width: 82%;
    height: 100%;
    border-radius: 999px;
    background: var(--blue);
}

.answer-item {
    border-top: 1px solid #EDF2F7;
    padding: 0.75rem 0;
}

.answer-item:first-of-type {
    border-top: none;
}

.answer-item strong {
    display: block;
    margin-bottom: 0.35rem;
    color: var(--text);
    font-size: 0.82rem;
}

.answer-item p {
    margin: 0.25rem 0;
    color: var(--muted);
    font-size: 0.78rem;
    line-height: 1.45;
}

.answer-score {
    float: right;
    border-radius: 999px;
    background: #E8F0FF;
    color: #315A9B;
    padding: 0.25rem 0.48rem;
    font-size: 0.68rem;
    font-weight: 800;
}

.insight-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
    margin-top: 1rem;
}

.skill-panel,
.project-panel {
    padding: 1.25rem;
}

.skill-row {
    display: grid;
    grid-template-columns: 95px 1fr 38px;
    align-items: center;
    gap: 0.55rem;
    margin: 0.65rem 0;
    color: var(--text);
    font-size: 0.78rem;
}

.skill-track {
    height: 7px;
    border-radius: 999px;
    background: #E9EEF5;
    overflow: hidden;
}

.skill-track div {
    height: 100%;
    border-radius: 999px;
    background: var(--blue);
}

.project-panel {
    background: #FDFEFF;
}

.project-panel h4 {
    margin: 0 0 0.5rem;
    color: var(--navy);
    font-size: 1rem;
}

.project-panel p {
    color: var(--muted);
    font-size: 0.78rem;
    line-height: 1.55;
}

.why-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1.25rem;
}

.why-column {
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.35rem;
}

.why-column h3 {
    margin: 0 0 1rem;
    color: var(--navy);
}

.why-list {
    display: grid;
    gap: 0.8rem;
}

.why-item {
    display: grid;
    grid-template-columns: 34px 1fr;
    align-items: start;
    color: var(--muted);
    line-height: 1.55;
}

.why-number {
    display: grid;
    place-items: center;
    width: 24px;
    height: 24px;
    border-radius: 7px;
    background: #EEF2F7;
    color: #52627A;
    font-size: 0.72rem;
    font-weight: 800;
}

.why-column.solution .why-number {
    background: #DBEAFE;
    color: #1D4ED8;
}

.final-cta {
    border-radius: 18px;
    background: var(--navy);
    padding: 3.3rem 3rem;
    text-align: center;
}

.final-cta .cta-heading {
    margin: 0 0 0.75rem;
    color: #FFFFFF;
    font-size: clamp(1.8rem, 3vw, 2.65rem);
}

.final-cta p {
    max-width: 650px;
    margin: 0 auto 1.35rem;
    color: #C7D2E2;
    line-height: 1.7;
}

.cta-action {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-height: 44px;
    border-radius: 10px;
    background: #2563EB;
    color: #FFFFFF;
    padding: 0.72rem 1.35rem;
    text-decoration: none;
    font-size: 0.92rem;
    font-weight: 800;
}

.cta-action:hover {
    background: #1D4ED8;
    color: #FFFFFF;
}

.cta-secondary {
    display: block;
    margin-top: 0.9rem;
    color: #CBD5E1;
    font-size: 0.82rem;
}

.landing-footer {
    display: grid;
    grid-template-columns: 1.4fr 0.8fr 0.8fr;
    gap: 2rem;
    margin-top: 1.2rem;
    padding: 2.5rem 0 1.2rem;
    border-top: 1px solid var(--border);
}

.landing-footer p {
    max-width: 430px;
    color: var(--muted);
    line-height: 1.65;
}

.footer-links {
    display: grid;
    gap: 0.65rem;
}

.footer-links a {
    color: var(--muted);
    text-decoration: none;
    font-size: 0.86rem;
}

.footer-links a:hover {
    color: var(--blue);
}

.footer-bottom {
    grid-column: 1 / -1;
    border-top: 1px solid var(--border);
    padding-top: 1rem;
    color: #94A3B8;
    font-size: 0.78rem;
}

div.stButton > button {
    border-radius: 10px;
    min-height: 44px;
    border: 1px solid var(--border);
    font-weight: 750;
}

div.stButton > button[kind="primary"] {
    border-color: var(--blue);
    background: var(--blue);
}

div.stButton > button[kind="primary"]:hover {
    border-color: var(--blue-dark);
    background: var(--blue-dark);
}

@media (max-width: 900px) {
    .landing-nav {
        display: none;
    }

    .hero-section {
        padding-top: 3.5rem;
    }

    .feature-grid,
    .steps-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .value-strip {
        grid-template-columns: repeat(2, 1fr);
    }

    .value-item:nth-child(2) {
        border-right: none;
    }

    .value-item:nth-child(-n+2) {
        border-bottom: 1px solid var(--border);
    }

    .step-item:not(:last-child)::after {
        display: none;
    }

    .dashboard-preview {
        grid-template-columns: 1fr;
    }
}

@media (max-width: 640px) {
    .main .block-container {
        padding-left: 0.8rem;
        padding-right: 0.8rem;
    }

    .landing-header {
        margin-left: 0;
        margin-right: 0;
        padding-left: 0.8rem;
        padding-right: 0.8rem;
    }

    .hero-section {
        padding-top: 2.5rem;
    }

    .hero-title {
        font-size: 2.45rem;
    }

    .hero-copy {
        font-size: 0.98rem;
    }

    .preview-body {
        grid-template-columns: 1fr;
    }

    .preview-side {
        display: none;
    }

    .value-strip,
    .feature-grid,
    .steps-grid,
    .mode-grid,
    .why-grid,
    .insight-grid,
    .landing-footer {
        grid-template-columns: 1fr;
    }

    .value-item,
    .value-item:nth-child(2),
    .value-item:nth-child(-n+2) {
        border-right: none;
        border-bottom: 1px solid var(--border);
    }

    .value-item:last-child {
        border-bottom: none;
    }

    .landing-section,
    .scorecard-section {
        padding: 3.2rem 0;
    }

    .feature-card {
        min-height: 0;
    }

    .steps-grid {
        gap: 1.5rem;
    }

    .step-item {
        border-left: 1px solid #C9D8ED;
        padding-left: 1rem;
        margin-left: 21px;
    }

    .step-number {
        margin-left: -22px;
        background: #FFFFFF;
    }

    .mode-panel p {
        min-height: 0;
    }

    .final-cta {
        padding: 2.5rem 1.2rem;
    }

    .landing-footer {
        margin-top: 0;
    }
}
</style>
"""


def _icon(text: str) -> str:
    return f'<div class="feature-icon" aria-hidden="true">{text}</div>'


def render_landing_page() -> None:
    st.markdown(LANDING_CSS, unsafe_allow_html=True)

    st.markdown('<div id="home" class="landing-header"></div>', unsafe_allow_html=True)
    header_left, header_nav, header_action = st.columns([1.25, 2.05, 1.15], vertical_alignment="center")
    with header_left:
        st.markdown(
            '<a class="landing-logo" href="?view=landing#home">'
            '<span class="logo-mark">IA</span><span>InterviewAI</span>'
            '</a>',
            unsafe_allow_html=True,
        )
    with header_nav:
        st.markdown(
            '<div class="landing-nav">'
            '<a href="#home">Home</a>'
            '<a href="#features">Features</a>'
            '<a href="#how-it-works">How It Works</a>'
            '<a href="#why-interviewai">Why InterviewAI</a>'
            '</div>',
            unsafe_allow_html=True,
        )
    with header_action:
        if st.button("Go to Dashboard", type="primary", use_container_width=True, key="header_dashboard"):
            go_to_dashboard()

    hero_left, hero_right = st.columns([1.12, 0.88], gap="large")
    with hero_left:
        st.markdown('<div class="hero-section">', unsafe_allow_html=True)
        st.markdown('<span class="eyebrow">AI-Powered Interview Preparation</span>', unsafe_allow_html=True)
        st.markdown(
            '<h1 class="hero-title">Your Next Interview.<br><span>Your Best Performance.</span></h1>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="hero-copy">Practice smarter, build confidence, and discover your potential '
            'with personalized AI-powered interviews. Get detailed feedback, identify skill gaps, '
            'and prepare for the job you want.</p>',
            unsafe_allow_html=True,
        )
        cta_primary, cta_secondary = st.columns(2)
        with cta_primary:
            if st.button("Start Your Interview", type="primary", use_container_width=True, key="hero_start"):
                go_to_dashboard()
        with cta_secondary:
            st.link_button(
                "Explore Features",
                "?view=landing#features",
                use_container_width=True,
                key="hero_features",
            )
        st.link_button(
            "Try Demo",
            "?view=demo",
            use_container_width=False,
            key="hero_demo",
        )
        st.markdown(
            '<div class="trust-row">'
            '<span><i class="trust-dot"></i>5-Minute Practice Interviews</span>'
            '<span><i class="trust-dot"></i>Video &amp; Text Modes</span>'
            '<span><i class="trust-dot"></i>Personalized AI Feedback</span>'
            '</div>',
            unsafe_allow_html=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)
    with hero_right:
        st.markdown(
            '<div class="hero-section">'
            '<div class="preview-shell">'
            '<div class="preview-topbar"><i class="preview-dot"></i><i class="preview-dot"></i>'
            '<i class="preview-dot"></i><span style="margin-left:auto">Interview preview</span></div>'
            '<div class="preview-body">'
            '<div class="preview-card">'
            '<div class="avatar-preview"><div class="avatar-face">AI</div><div>'
            '<h4>AI Interviewer</h4><div class="preview-role">Python Developer</div></div></div>'
            '<div class="progress-track"><div></div></div>'
            '<div class="preview-question"><strong>Question 4 of 8</strong>'
            'Describe a Python project from your resume and explain a technical challenge you solved.</div>'
            '<div class="mode-pills"><span>Video</span><span>Text</span></div>'
            '</div>'
            '<div class="preview-side"><h4>Practice Score</h4>'
            '<div class="score-ring">82</div>'
            '<div class="preview-metrics">'
            '<div class="preview-metric"><span>Technical</span><strong>85 / 100</strong></div>'
            '<div class="preview-metric"><span>Communication</span><strong>78 / 100</strong></div>'
            '</div></div>'
            '</div></div></div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="value-strip">'
        '<div class="value-item"><strong>Practice Anytime</strong></div>'
        '<div class="value-item"><strong>Personalized Questions</strong></div>'
        '<div class="value-item"><strong>Instant Feedback</strong></div>'
        '<div class="value-item"><strong>Clear Skill Roadmap</strong></div>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div id="features" class="landing-section section-anchor">', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-heading"><h2>Everything You Need to Ace Your Next Interview</h2>'
        '<p>From resume analysis to personalized feedback, every step is designed to make your '
        'interview preparation more effective.</p></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="feature-grid">'
        '<article class="feature-card">' + _icon('PDF') +
        '<h3>AI-Powered Resume Analysis</h3><p>Upload your resume and let AI understand your education, '
        'skills, projects, and experience to create a more relevant interview experience.</p></article>'
        '<article class="feature-card">' + _icon('AV') +
        '<h3>Two Interview Modes</h3><p>Choose between a realistic video interview with an AI avatar or '
        'a convenient text-based interview.</p></article>'
        '<article class="feature-card">' + _icon('AI') +
        '<h3>Personalized AI Questions</h3><p>Answer questions tailored to your selected job role and resume, '
        'making every practice session relevant to your career goals.</p></article>'
        '<article class="feature-card">' + _icon('SC') +
        '<h3>Detailed Performance Scorecard</h3><p>Understand your performance with answer-wise feedback, '
        'strengths, improvement areas, missing skills, and a recommended next project.</p></article>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div id="how-it-works" class="landing-section section-anchor">', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-heading"><h2>From Resume to Interview-Ready in 4 Simple Steps</h2>'
        '<p>Getting started is simple. Follow a guided process and receive actionable feedback.</p></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="steps-grid">'
        '<article class="step-item"><div class="step-number">01</div><h3>Upload Your Resume</h3>'
        '<p>Enter your name and target job role, then upload your resume in PDF format.</p></article>'
        '<article class="step-item"><div class="step-number">02</div><h3>Choose Your Interview Mode</h3>'
        '<p>Select a video interview with an AI avatar or a text-based conversation.</p></article>'
        '<article class="step-item"><div class="step-number">03</div><h3>Complete Your 5-Minute Interview</h3>'
        '<p>Answer AI-generated questions designed around your resume and selected job role.</p></article>'
        '<article class="step-item"><div class="step-number">04</div><h3>Get Your Personalized Scorecard</h3>'
        '<p>Review your overall score, answer-wise feedback, missing skills, and recommended next project.</p></article>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div id="interview-modes" class="landing-section section-anchor">', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-heading"><h2>Practice Your Way</h2>'
        '<p>Choose the interview experience that makes you most comfortable.</p></div>',
        unsafe_allow_html=True,
    )
    mode_left, mode_right = st.columns(2, gap="medium")
    with mode_left:
        st.markdown(
            '<article class="mode-panel"><div class="mode-preview video-preview">'
            '<div class="video-person">AI</div></div>'
            '<h3>Face-to-Face AI Practice</h3>'
            '<p>Experience a more realistic interview with an AI-powered video avatar. '
            'Practice communicating your thoughts as if you were speaking with a real interviewer.</p>'
            '<div class="feature-labels"><span>AI Video Avatar</span><span>Real-Time Conversation</span>'
            '<span>Five-Minute Practice</span></div></article>',
            unsafe_allow_html=True,
        )
        if st.button("Try Video Interview", type="primary", use_container_width=True, key="video_mode"):
            go_to_dashboard()
    with mode_right:
        st.markdown(
            '<article class="mode-panel"><div class="mode-preview chat-preview">'
            '<div class="chat-bubble ai">What project from your resume demonstrates your strongest technical skill?</div>'
            '<div class="chat-bubble user">I built a Random Forest model for hobby prediction.</div>'
            '</div><h3>Practice Through Conversation</h3>'
            '<p>Prefer typing your answers? Practice with an AI chatbot that asks relevant questions '
            'and evaluates your responses.</p>'
            '<div class="feature-labels"><span>AI Chatbot</span><span>Role-Based Questions</span>'
            '<span>Personalized Feedback</span></div></article>',
            unsafe_allow_html=True,
        )
        if st.button("Try Text Interview", type="primary", use_container_width=True, key="text_mode"):
            go_to_dashboard()
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div id="scorecard" class="landing-section scorecard-section section-anchor">', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-heading"><h2>More Than a Score. A Clear Path to Improvement.</h2>'
        '<p>Every interview ends with actionable insights that help you understand where you stand '
        'and what to improve next.</p></div>'
        '<div style="text-align:center"><span class="illustrative-label">Illustrative preview - not real candidate results</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="dashboard-preview">'
        '<div class="score-main"><h3>Overall Performance</h3>'
        '<div class="big-score"><strong>82</strong><span>/100</span></div>'
        '<div class="score-bar"><div></div></div>'
        '<p style="color:#64748B;font-size:.82rem;line-height:1.55">'
        'Strong project knowledge with opportunities to improve structured examples and technical depth.</p></div>'
        '<div class="answer-panel"><h3>Answer-Wise Feedback</h3>'
        '<div class="answer-item"><span class="answer-score">8 / 10</span>'
        '<strong>Explain a project from your resume.</strong>'
        '<p><b>Strength:</b> Clear description of the model and objective.</p>'
        '<p><b>Improve:</b> Quantify outcomes and explain trade-offs.</p></div>'
        '<div class="answer-item"><span class="answer-score">7 / 10</span>'
        '<strong>How would you clean inconsistent SQL data?</strong>'
        '<p><b>Strength:</b> Mentioned validation and handling duplicates.</p>'
        '<p><b>Improve:</b> Add a concrete query example.</p></div>'
        '</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="insight-grid">'
        '<div class="skill-panel"><h3>Skill Gap Analysis</h3>'
        '<div class="skill-row"><b>Python</b><div class="skill-track"><div style="width:82%"></div></div><span>82%</span></div>'
        '<div class="skill-row"><b>SQL</b><div class="skill-track"><div style="width:72%"></div></div><span>72%</span></div>'
        '<div class="skill-row"><b>Communication</b><div class="skill-track"><div style="width:78%"></div></div><span>78%</span></div>'
        '<div class="skill-row"><b>Problem Solving</b><div class="skill-track"><div style="width:75%"></div></div><span>75%</span></div>'
        '</div>'
        '<div class="project-panel"><h3>Next Project Recommendation</h3>'
        '<h4>Build an AI-Powered Job Recommendation System</h4>'
        '<p><b>Why:</b> It combines text processing, machine learning, and job-market matching.</p>'
        '<p><b>Develops:</b> Python, SQL, NLP, API integration, and system design.</p>'
        '<p><b>Outcome:</b> A portfolio project that demonstrates practical product and data skills.</p>'
        '</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div id="why-interviewai" class="landing-section section-anchor">', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-heading"><h2>Prepare With Purpose. Improve With Confidence.</h2></div>'
        '<div class="why-grid">'
        '<div class="why-column"><h3>Common Interview Challenges</h3><div class="why-list">'
        '<div class="why-item"><span class="why-number">1</span><span>Not knowing what interviewers expect.</span></div>'
        '<div class="why-item"><span class="why-number">2</span><span>Difficulty identifying personal weaknesses.</span></div>'
        '<div class="why-item"><span class="why-number">3</span><span>Limited opportunities for realistic practice.</span></div>'
        '<div class="why-item"><span class="why-number">4</span><span>Not knowing which skills to learn next.</span></div>'
        '</div></div>'
        '<div class="why-column solution"><h3>How InterviewAI Helps</h3><div class="why-list">'
        '<div class="why-item"><span class="why-number">1</span><span>Resume-based interview preparation.</span></div>'
        '<div class="why-item"><span class="why-number">2</span><span>Personalized AI-generated questions.</span></div>'
        '<div class="why-item"><span class="why-number">3</span><span>Answer-by-answer feedback.</span></div>'
        '<div class="why-item"><span class="why-number">4</span><span>Missing-skill identification and a recommended project.</span></div>'
        '</div></div></div>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="landing-section">'
        '<div class="final-cta">'
        '<h2 class="cta-heading">Your Dream Job Starts With Better Preparation.</h2>'
        '<p>Take five minutes to practice today. Discover your strengths, improve your answers, '
        'and take the next step toward your career.</p>'
        '<a class="cta-action" href="?view=dashboard">Go to Dashboard</a>'
        '<br><br><a class="cta-action" href="?view=demo" style="background:#FFFFFF;color:#2563EB">Try Demo</a>'
        '<span class="cta-secondary">Start practicing at your own pace.</span>'
        '</div></div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<footer class="landing-footer">'
        '<div><a class="landing-logo" href="?view=landing#home"><span class="logo-mark">IA</span>'
        '<span>InterviewAI</span></a>'
        '<p>An AI-powered interview preparation platform helping students practice, improve, '
        'and prepare for their next opportunity.</p></div>'
        '<div class="footer-links"><a href="#home">Home</a><a href="#features">Features</a>'
        '<a href="#how-it-works">How It Works</a><a href="#interview-modes">Interview Modes</a></div>'
        '<div class="footer-links"><a href="?view=dashboard">Go to Dashboard</a></div>'
        '<div class="footer-bottom">© 2026 InterviewAI. Built to help you prepare with confidence.</div>'
        '</footer>',
        unsafe_allow_html=True,
    )
