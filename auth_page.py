import streamlit as st

from auth import authenticate, create_account


AUTH_CSS = """
<style>
:root {
    --blue: #2563EB;
    --navy: #0F172A;
    --text: #1E293B;
    --muted: #64748B;
    --border: #E2E8F0;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #FFFFFF;
}

.main .block-container {
    max-width: 980px;
    width: 100%;
    margin: 0 auto;
    padding: 0.35rem 1.25rem 2.5rem;
}

.auth-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 58px;
    margin-bottom: 1.25rem;
}

.auth-brand {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    color: var(--navy);
    text-decoration: none;
    font-size: 1.12rem;
    font-weight: 800;
}

.auth-mark {
    display: grid;
    place-items: center;
    width: 36px;
    height: 36px;
    border-radius: 8px;
    background: var(--blue);
    color: #FFFFFF;
}

.auth-info-card {
    min-height: 300px;
    margin-top: 0.15rem;
    border: 1px solid #DDE4EC;
    border-radius: 8px;
    background: #F7FBFF;
    padding: 2rem 2.1rem;
}

.auth-info-card h2 {
    margin: 0 0 1rem;
    color: var(--navy);
    font-size: 1.45rem;
    letter-spacing: -0.02em;
}

.auth-info-card p {
    margin: 0 0 1rem;
    color: #334155;
    line-height: 1.55;
}

.auth-info-card ul {
    margin: 0;
    padding-left: 1.25rem;
    color: #475569;
}

.auth-info-card li {
    margin: 0.45rem 0;
}

.auth-title {
    margin: 0 0 0.2rem;
    color: var(--navy);
    font-size: 2.05rem;
    line-height: 1.2;
    letter-spacing: -0.025em;
}

.auth-title-rule {
    width: 100%;
    height: 3px;
    margin: 0.55rem 0 1.35rem;
    background: linear-gradient(90deg, #F59E0B 0 58%, #DDE4EC 58% 100%);
}

.auth-form-card {
    border: 1px solid #EDF1F5;
    border-radius: 8px;
    background: #FFFFFF;
    padding: 1.15rem 1.1rem 0.8rem;
}

.auth-panel {
    min-height: 650px;
    border: 1px solid var(--border);
    background: #FFFFFF;
    border-radius: 8px;
    padding: 1.15rem 1.1rem 0.8rem;
}

.auth-panel h1 {
    margin: 0 0 0.55rem;
    color: var(--navy);
    letter-spacing: -0.03em;
    font-size: clamp(2rem, 4vw, 3rem);
}

.auth-panel > p {
    margin: 0 0 1.6rem;
    color: var(--muted);
    line-height: 1.65;
}

.auth-aside {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 650px;
    background: #0F172A;
    color: #FFFFFF;
    border-radius: 0 20px 20px 0;
    padding: 3rem 2.5rem;
}

.auth-aside h2 {
    max-width: 390px;
    margin: 0 0 1rem;
    font-size: 2rem;
    letter-spacing: -0.035em;
}

.auth-aside p {
    color: #CBD5E1;
    line-height: 1.7;
}

.auth-preview {
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.06);
    padding: 1.1rem;
}

.auth-preview-line {
    height: 8px;
    margin: 0.65rem 0;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.16);
}

.auth-preview-line.active {
    width: 82%;
    background: #60A5FA;
}

.auth-footer-link {
    color: var(--muted);
    text-align: center;
    margin: 0.25rem 0 0;
    font-size: 0.82rem;
}

.auth-footer-link a {
    color: var(--blue);
    font-weight: 750;
    text-decoration: none;
}

div[data-testid="stTextInput"] input {
    min-height: 46px;
    border: 1.5px solid #1E293B;
    border-radius: 7px;
    background: #FFFFFF;
}

div.stButton > button {
    min-height: 46px;
    border: 1px solid #DDE4EC;
    border-radius: 7px;
    background: #FFFFFF;
    color: #334155;
    font-weight: 650;
}

div.stButton > button[kind="primary"] {
    background: var(--blue);
    border-color: var(--blue);
    color: #FFFFFF;
}

.auth-back-link {
    display: inline-block;
    margin-top: 0.75rem;
    color: #334155;
    text-decoration: none;
    font-size: 0.82rem;
}

.auth-back-link:hover {
    color: var(--blue);
}

@media (max-width: 900px) {
    .auth-info-card {
        display: none;
    }
    .main .block-container { max-width: 620px; }
}

@media (max-width: 640px) {
    .main .block-container {
        padding: 0.8rem;
    }
    .auth-header {
        margin-bottom: 1rem;
    }
    .auth-title { font-size: 1.75rem; }
}
</style>
"""


def _enter_authenticated_session(account: dict[str, str]) -> None:
    st.session_state.authenticated = True
    st.session_state.demo_mode = False
    st.session_state.account = account
    st.query_params["view"] = "dashboard"
    st.rerun()


def enter_demo() -> None:
    st.session_state.authenticated = False
    st.session_state.demo_mode = True
    st.session_state.account = {"name": "Demo User", "email": "demo@interviewai.local"}
    st.query_params["view"] = "dashboard"
    st.rerun()


def render_login_page() -> None:
    st.markdown(AUTH_CSS, unsafe_allow_html=True)
    st.markdown(
        '<div class="auth-header">'
        '<a class="auth-brand" href="?view=landing"><span class="auth-mark">IA</span><span>InterviewAI</span></a>'
        '</div>',
        unsafe_allow_html=True,
    )

    left, right = st.columns([1, 1.05], gap="large")
    with left:
        st.markdown(
            '<div class="auth-info-card">'
            '<h2>Create a stronger first impression.</h2>'
            '<p>Create your free account to begin personalized interview practice.</p>'
            '<ul><li>Practice with personalized interview questions</li>'
            '<li>Choose video or text interview mode</li>'
            '<li>Get focused feedback and a clear next step</li></ul>'
            '</div>',
            unsafe_allow_html=True,
        )

    with right:
        st.markdown('<h1 class="auth-title">Welcome back</h1>', unsafe_allow_html=True)
        st.markdown('<div class="auth-title-rule"></div>', unsafe_allow_html=True)
        with st.container(border=True):
            email = st.text_input("Email address", key="login_email", placeholder="you@example.com")
            password = st.text_input("Password", key="login_password", type="password", placeholder="Enter your password")

            if st.button("Sign in", type="primary", use_container_width=True, key="login_submit"):
                success, account, message = authenticate(email, password)
                if success and account is not None:
                    _enter_authenticated_session(account)
                else:
                    st.error(message)

            if st.button("Try Demo", use_container_width=True, key="login_demo"):
                enter_demo()

        st.markdown(
            '<p class="auth-footer-link">New to InterviewAI? '
            '<a href="?view=signup">Create an account</a></p>'
            '<a class="auth-back-link" href="?view=landing">Back to home</a>',
            unsafe_allow_html=True,
        )


def render_signup_page() -> None:
    st.markdown(AUTH_CSS, unsafe_allow_html=True)
    st.markdown(
        '<div class="auth-header">'
        '<a class="auth-brand" href="?view=landing"><span class="auth-mark">IA</span><span>InterviewAI</span></a>'
        '</div>',
        unsafe_allow_html=True,
    )

    left, right = st.columns([1, 1.05], gap="large")
    with left:
        st.markdown(
            '<div class="auth-info-card">'
            '<h2>Create a stronger first impression.</h2>'
            '<p>Create your free account to begin personalized interview practice.</p>'
            '<ul><li>Practice with personalized interview questions</li>'
            '<li>Choose video or text interview mode</li>'
            '<li>Get focused feedback and a clear next step</li></ul>'
            '</div>',
            unsafe_allow_html=True,
        )

    with right:
        st.markdown('<h1 class="auth-title">Create your account</h1>', unsafe_allow_html=True)
        st.markdown('<div class="auth-title-rule"></div>', unsafe_allow_html=True)
        with st.container(border=True):
            name = st.text_input("Full name", key="signup_name", placeholder="Alex Morgan")
            email = st.text_input("Email address", key="signup_email", placeholder="you@example.com")
            password = st.text_input("Password", key="signup_password", type="password", placeholder="Password (8+ characters)")
            confirm_password = st.text_input(
                "Confirm password",
                key="signup_confirm_password",
                type="password",
                placeholder="Re-enter your password",
            )

            if st.button("Create account", type="primary", use_container_width=True, key="signup_submit"):
                if password != confirm_password:
                    st.error("Passwords do not match.")
                else:
                    success, message = create_account(name, email, password)
                    if success:
                        st.success("Account created. Please sign in.")
                        st.query_params["view"] = "login"
                        st.rerun()
                    else:
                        st.error(message)

            if st.button("Try Demo", use_container_width=True, key="signup_demo"):
                enter_demo()

        st.markdown(
            '<p class="auth-footer-link">Already have an account? '
            '<a href="?view=login">Sign in</a></p>'
            '<a class="auth-back-link" href="?view=landing">Back to home</a>',
            unsafe_allow_html=True,
        )
