import datetime
import html
import os
import time
from html import escape

import streamlit as st

from ai_helpers import (
    analyze_resume,
    build_final_result,
    evaluate_answer,
    generate_questions,
    groq_status,
)
from avatar import avatar_status, create_managed_agent, get_agent_transcript
from auth_page import render_login_page, render_signup_page
from landing_page import render_landing_page
from utils import create_session, extract_pdf_text, validate_pdf


st.set_page_config(
    page_title="AI Interviewer",
    page_icon="AI",
    layout="wide",
)

view = st.query_params.get("view", "landing")

if view == "landing":
    render_landing_page()
    st.stop()

if view == "login":
    render_login_page()
    st.stop()

if view == "signup":
    render_signup_page()
    st.stop()

if view == "demo":
    st.session_state.authenticated = False
    st.session_state.demo_mode = True
    st.session_state.account = {"name": "Demo User", "email": "demo@interviewai.local"}
    st.query_params["view"] = "dashboard"
    st.rerun()

if view not in ("dashboard", "landing", "login", "signup", "demo"):
    st.query_params["view"] = "landing"
    st.rerun()

if view == "dashboard" and not st.session_state.get("authenticated", False) and not st.session_state.get("demo_mode", False):
    st.query_params["view"] = "login"
    st.rerun()

st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background: #F8FAFC;
    }
    [data-testid="stMain"] {
        background: #F8FAFC;
    }
    .main .block-container {
        width: 100%;
        max-width: none;
        padding: 1.25rem 2.25rem 3rem;
    }
    [data-testid="stSidebar"] {
        width: 280px;
        min-width: 280px;
        background: #111827;
        border-right: 1px solid #1F2937;
    }
    [data-testid="stSidebarContent"] {
        padding: 1.25rem 1rem;
    }
    [data-testid="stSidebar"] * {color: #f9fafb;}
    [data-testid="stHeader"] {
        background: rgba(248, 250, 252, 0.96);
    }
    [data-testid="column"] {
        min-width: 0;
    }
    .hero {
        width: 100%;
        padding: 1.35rem 1.75rem;
        border-radius: 18px;
        background: linear-gradient(135deg,#EFF6FF,#FAFAFF);
        border:1px solid #E2E8F0;
    }
    .step {
        display:inline-block;
        background:#ede9fe;
        color:#4c1d95;
        border-radius:999px;
        padding:.35rem .75rem;
        font-size:.82rem;
        font-weight:750;
    }
    .question-card {
        width: 100%;
        border:1px solid #e2e8f0;
        border-radius:16px;
        padding:1.35rem 1.5rem;
        background:white;
        box-shadow: 0 8px 24px rgba(15,23,42,.05);
    }
    .metric-card {
        width:100%;
        min-height:115px;
        border:1px solid #e2e8f0;
        border-radius:14px;
        padding:1.15rem;
        background:white;
        box-shadow: 0 6px 18px rgba(15,23,42,.04);
    }
    .candidate-intake {
        max-width: 860px;
        margin: 0 auto;
        padding: 1.5rem;
        border: 1px solid #E2E8F0;
        border-radius: 20px;
        background: #FFFFFF;
        box-shadow: 0 16px 42px rgba(15,23,42,.07);
    }
    .interviewer-heading {
        display: flex;
        align-items: center;
        gap: .85rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid #E8EEF5;
        margin-bottom: 1rem;
    }
    .interviewer-avatar {
        display: grid;
        place-items: center;
        width: 48px;
        height: 48px;
        flex: 0 0 48px;
        border: 3px solid #DBEAFE;
        border-radius: 50%;
        background: linear-gradient(145deg,#EFF6FF,#C7DDFB);
        color: #1D4ED8;
        font-size: .9rem;
        font-weight: 850;
        letter-spacing: .03em;
    }
    .interviewer-name {
        color: #0F172A;
        font-size: 1rem;
        font-weight: 800;
    }
    .interviewer-status {
        margin-top: .15rem;
        color: #64748B;
        font-size: .78rem;
    }
    .chat-message {
        display: flex;
        gap: .7rem;
        align-items: flex-start;
        margin: .85rem 0;
    }
    .chat-message.candidate {
        justify-content: flex-end;
    }
    .chat-bubble {
        max-width: min(82%, 620px);
        border: 1px solid #E2E8F0;
        border-radius: 4px 16px 16px 16px;
        background: #F8FAFC;
        padding: .8rem 1rem;
        color: #1E293B;
        line-height: 1.55;
    }
    .chat-message.candidate .chat-bubble {
        border-color: #2563EB;
        border-radius: 16px 4px 16px 16px;
        background: #2563EB;
        color: #FFFFFF;
    }
    .chat-mini-avatar {
        display: grid;
        place-items: center;
        width: 30px;
        height: 30px;
        flex: 0 0 30px;
        border-radius: 50%;
        background: #EAF2FF;
        color: #1D4ED8;
        font-size: .65rem;
        font-weight: 850;
    }
    .chat-question-title {
        margin: .5rem 0 .35rem;
        color: #0F172A;
        font-size: 1.05rem;
        font-weight: 750;
    }
    .typing-indicator {
        display: flex;
        align-items: center;
        gap: .6rem;
        margin: .9rem 0;
        color: #64748B;
        font-size: .82rem;
    }
    .typing-dots {
        display: inline-flex;
        align-items: center;
        gap: 4px;
        min-height: 28px;
        padding: 0 .7rem;
        border: 1px solid #E2E8F0;
        border-radius: 999px;
        background: #F8FAFC;
    }
    .typing-dots span {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #2563EB;
        animation: rahul-typing 1s infinite ease-in-out;
    }
    .typing-dots span:nth-child(2) { animation-delay: .15s; }
    .typing-dots span:nth-child(3) { animation-delay: .3s; }
    @keyframes rahul-typing {
        0%, 60%, 100% { transform: translateY(0); opacity: .45; }
        30% { transform: translateY(-4px); opacity: 1; }
    }
    .chat-form-hint {
        color: #64748B;
        font-size: .8rem;
    }
    div[data-testid="stTextInput"] input,
    div[data-testid="stTextArea"] textarea {
        border-radius: 10px;
    }
    div.stButton > button {
        min-height: 44px;
        border-radius: 10px;
    }
    div.stButton > button[kind="primary"] {
        background: #2563EB;
        border-color: #2563EB;
    }
    [data-testid="stExpander"] {
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        background: #FFFFFF;
    }
    @media (max-width: 900px) {
        [data-testid="stSidebar"] {
            width: 240px;
            min-width: 240px;
        }
        .main .block-container {
            padding: 1rem 1.25rem 2.5rem;
        }
    }
    @media (max-width: 640px) {
        [data-testid="stSidebar"] {
            width: 210px;
            min-width: 210px;
        }
        .main .block-container {
            padding: 0.75rem 0.8rem 2rem;
        }
        .hero,
        .question-card,
        .metric-card {
            border-radius: 12px;
            padding: 1rem;
        }
        .candidate-intake {
            padding: 1rem;
            border-radius: 14px;
        }
        .chat-bubble {
            max-width: 90%;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def reset_interview():
    for key in list(st.session_state.keys()):
        if key not in ("details_name", "details_role", "authenticated", "demo_mode", "account"):
            del st.session_state[key]
    st.session_state["candidate_intake_stage"] = "name"
    st.session_state["candidate_intake_messages"] = []


def _render_candidate_message(speaker: str, message: str) -> None:
    safe_message = html.escape(message)
    if speaker == "candidate":
        markup = (
            '<div class="chat-message candidate">'
            f'<div class="chat-bubble">{safe_message}</div>'
            '</div>'
        )
    else:
        markup = (
            '<div class="chat-message">'
            '<div class="chat-mini-avatar">RH</div>'
            f'<div class="chat-bubble">{safe_message}</div>'
            '</div>'
        )
    st.markdown(markup, unsafe_allow_html=True)


def _show_rahul_typing(placeholder) -> None:
    placeholder.markdown(
        '<div class="typing-indicator">'
        '<span class="chat-mini-avatar">RH</span>'
        '<span class="typing-dots"><span></span><span></span><span></span></span>'
        '<span>Rahul is typing...</span>'
        '</div>',
        unsafe_allow_html=True,
    )
    time.sleep(1.5)


def _render_candidate_intake() -> None:
    stage = st.session_state.candidate_intake_stage
    messages = st.session_state.candidate_intake_messages

    st.markdown('<span class="step">Step 1 of 5</span>', unsafe_allow_html=True)
    st.markdown('<h1 style="margin:.75rem 0 .25rem;color:#0F172A">Let’s get to know you</h1>', unsafe_allow_html=True)
    st.markdown(
        '<p style="margin:0 0 1.2rem;color:#64748B">'
        'Rahul will ask a couple of quick questions before your practice interview.</p>',
        unsafe_allow_html=True,
    )

    spacer_left, chat_column, spacer_right = st.columns([1, 2.1, 1])
    with chat_column:
        st.markdown('<div class="candidate-intake">', unsafe_allow_html=True)
        st.markdown(
            '<div class="interviewer-heading">'
            '<div class="interviewer-avatar">RH</div><div>'
            '<div class="interviewer-name">Rahul</div>'
            '<div class="interviewer-status">AI Interviewer · Ready to help</div>'
            '</div></div>',
            unsafe_allow_html=True,
        )

        if not messages:
            _render_candidate_message(
                "rahul",
                "Hi! I’m Rahul, your AI interviewer. What is your name?",
            )
        else:
            for speaker, text in messages:
                _render_candidate_message(speaker, text)

        typing_placeholder = st.empty()

        if stage == "name":
            st.markdown('<div class="chat-question-title">What is your name?</div>', unsafe_allow_html=True)
            st.markdown('<div class="chat-form-hint">Enter the name you’d like Rahul to use.</div>', unsafe_allow_html=True)
            with st.form("candidate_name_form", clear_on_submit=True):
                name = st.text_input(
                    "Your name",
                    placeholder="For example, Alex Morgan",
                    label_visibility="collapsed",
                )
                submitted = st.form_submit_button("Send", type="primary", use_container_width=True)
            if submitted:
                if not name.strip():
                    st.error("Please enter your name to continue.")
                else:
                    _show_rahul_typing(typing_placeholder)
                    st.session_state.details_name = name.strip()
                    st.session_state.candidate_intake_messages = [
                        ("candidate", name.strip()),
                        ("rahul", f"Nice to meet you, {name.strip()}! What role are you applying for?"),
                    ]
                    st.session_state.candidate_intake_stage = "role"
                    st.rerun()
        else:
            st.markdown('<div class="chat-question-title">What role are you applying for?</div>', unsafe_allow_html=True)
            st.markdown('<div class="chat-form-hint">This helps tailor your practice interview.</div>', unsafe_allow_html=True)
            with st.form("candidate_role_form", clear_on_submit=True):
                role = st.text_input(
                    "Target role",
                    placeholder="For example, Data Analyst",
                    label_visibility="collapsed",
                )
                submitted = st.form_submit_button("Send", type="primary", use_container_width=True)
            if submitted:
                if not role.strip():
                    st.error("Please enter the role you are applying for.")
                else:
                    _show_rahul_typing(typing_placeholder)
                    st.session_state.details_role = role.strip()
                    st.session_state.session = create_session(
                        st.session_state.details_name,
                        role.strip(),
                    )
                    st.session_state.step = 2
                    st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)


def _finish_video_interview(session):
    try:
        with st.spinner("Retrieving and evaluating the avatar interview transcript..."):
            transcript = get_agent_transcript(session["bey_agent_id"])
            user_answers = [item["message"].strip() for item in transcript
                            if item["sender"] == "user" and item["message"].strip()]
            if not user_answers:
                raise RuntimeError("No spoken answers were found yet. Finish the avatar conversation and retry.")

            answers = []
            for question, answer in zip(session["questions"], user_answers):
                evaluation = evaluate_answer(
                    question["question"],
                    answer,
                    session["target_role"],
                    question["category"],
                    session["resume_summary"],
                )
                answers.append({
                    "question_id": question["question_id"],
                    "question": question["question"],
                    "answer_text": answer,
                    "category": question["category"],
                    "evaluation": evaluation,
                })

        session["answers"] = answers
        session["status"] = "completed" if len(answers) == len(session["questions"]) else "cancelled"
        session["final_result"] = build_final_result(answers)
        session["completed_at"] = datetime.datetime.now().isoformat(timespec="minutes")
        st.session_state.step = 6
        st.rerun()
    except (RuntimeError, ValueError, KeyError) as exc:
        st.error(str(exc))
    except Exception:
        st.error("Could not score the video interview. Your session is preserved; retry after checking Groq configuration.")


def _render_video_interview(session):
    st.markdown('<span class="step">Video interview</span>', unsafe_allow_html=True)
    st.subheader("Speak with your AI interviewer")
    st.info("Allow camera and microphone access in the avatar panel. The avatar will ask your prepared questions in order.")
    st.iframe(
        (
            f'<iframe src="{escape(session["bey_agent_url"], quote=True)}" '
            'title="Beyond Presence AI interviewer" width="100%" height="660" '
            'frameborder="0" allow="camera; microphone; fullscreen" allowfullscreen '
            'style="border:0; max-width:100%;"></iframe>'
        ),
        height=680,
        alt="Beyond Presence AI interviewer",
    )
    st.warning(
        "If the avatar says it cannot take more calls, Beyond Presence may have an active session "
        "or a plan usage/concurrency limit. End other calls in Beyond Presence before retrying."
    )
    st.markdown(
        "[Check conversations](https://bey.studio/conversations) · "
        "[Check usage analytics](https://bey.studio/analytics)"
    )
    st.caption(
        "Your resume summary and question plan are provided to the interviewer. "
        "After the conversation ends, select the button below to retrieve your transcript and score it."
    )
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Finish video interview and score my answers", type="primary", use_container_width=True):
            _finish_video_interview(session)
    with col2:
        if st.button("Switch to text interview", use_container_width=True):
            session["interview_mode"] = "text"
            st.session_state.current_index = len(session.get("answers", []))
            st.rerun()


def init_state():
    defaults = {
        "step": 1,
        "session": None,
        "current_index": 0,
        "interview_started": False,
        "submitted_for_index": None,
        "candidate_intake_stage": "name",
        "candidate_intake_messages": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()


def render_sidebar():
    with st.sidebar:
        st.markdown("## AI Interviewer")
        account = st.session_state.get("account")
        if st.session_state.get("demo_mode"):
            st.caption("Demo account - no sign-in required")
        elif account:
            st.caption(account["name"])
            st.caption(account["email"])
        steps = ["Candidate", "Resume", "Review", "Mode", "Interview", "Results"]
        current = st.session_state.step - 1
        for i, label in enumerate(steps):
            prefix = "✓" if i < current else "•"
            if i == current:
                st.markdown(f"**{prefix} {label}**")
            else:
                st.markdown(f"{prefix} {label}")
        st.divider()
        groq_ok, groq_message = groq_status()
        st.caption(("Groq connected" if groq_ok else "Groq setup needed") + "  \n" + groq_message)
        if st.button("Start over", use_container_width=True):
            reset_interview()
            st.rerun()
        if st.button("Log out", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.demo_mode = False
            st.session_state.account = None
            st.query_params["view"] = "landing"
            st.rerun()


render_sidebar()

step = st.session_state.step

if step == 1:
    _render_candidate_intake()

elif step == 2:
    st.markdown('<span class="step">Step 2 of 5</span>', unsafe_allow_html=True)
    st.subheader("Upload your resume")
    st.caption("PDF only. Scanned/image-only PDFs are not supported in this release.")
    uploaded = st.file_uploader("Resume PDF", type=["pdf"])

    max_mb = float(os.getenv("MAX_RESUME_SIZE_MB", "5"))
    valid, validation_message = validate_pdf(uploaded, max_mb) if uploaded else (False, "")
    if uploaded and not valid:
        st.error(validation_message)

    if st.button("Analyze resume", type="primary", disabled=uploaded is None, use_container_width=True):
        valid, validation_message = validate_pdf(uploaded, max_mb)
        if not valid:
            st.error(validation_message)
        else:
            with st.spinner("Extracting resume text..."):
                resume_text, extraction_error = extract_pdf_text(uploaded)
            if extraction_error:
                st.error(extraction_error)
            elif resume_text:
                st.session_state.session["resume_text"] = resume_text
                with st.spinner("Analyzing resume and preparing interview context..."):
                    try:
                        summary = analyze_resume(
                            resume_text,
                            st.session_state.session["target_role"],
                        )
                        st.session_state.session["resume_summary"] = summary
                        st.session_state.step = 3
                        st.rerun()
                    except (RuntimeError, ValueError, KeyError) as exc:
                        st.error(str(exc))
                        st.caption("Your uploaded resume and candidate details are preserved.")
                    except Exception:
                        st.error("Resume analysis failed due to an unexpected API response. Please retry.")

elif step == 3:
    st.markdown('<span class="step">Step 3 of 5</span>', unsafe_allow_html=True)
    st.subheader("Review your resume summary")
    summary = st.session_state.session["resume_summary"]

    st.markdown("**Summary**")
    st.write(summary.get("summary", "No summary available."))

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Skills**")
        skills = summary.get("skills", [])
        st.write(", ".join(skills) if skills else "No skills identified.")
        st.markdown("**Education**")
        st.write("\n".join(f"- {item}" for item in summary.get("education", [])) or "Not listed.")
    with c2:
        st.markdown("**Projects**")
        st.write("\n".join(f"- {item}" for item in summary.get("projects", [])) or "Not listed.")
        st.markdown("**Experience**")
        st.write("\n".join(f"- {item}" for item in summary.get("experience", [])) or "Not listed.")

    st.markdown("**Certifications**")
    st.write("\n".join(f"- {item}" for item in summary.get("certifications", [])) or "Not listed.")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Upload corrected resume", use_container_width=True):
            st.session_state.step = 2
            st.rerun()
    with col2:
        if st.button("Choose interview mode", type="primary", use_container_width=True):
            st.session_state.step = 4
            st.rerun()

elif step == 4:
    st.markdown('<span class="step">Step 4 of 5</span>', unsafe_allow_html=True)
    st.subheader("Choose interview mode")

    mode = st.radio(
        "Interview mode",
        options=["Text Interview", "Video Interview"],
        horizontal=True,
        label_visibility="collapsed",
    )

    if mode == "Text Interview":
        st.info("Answer questions by typing. This mode requires no camera or microphone.")
    else:
        avatar_ready, avatar_message = avatar_status()
        st.info("Video mode needs camera and microphone permission. " + avatar_message)
        st.caption(
            "The video interviewer uses a Beyond Presence Managed Agent. "
            "Groq and Beyond Presence process the resume context and interview transcript."
        )

    if st.button("Start interview", type="primary", use_container_width=True):
        video_mode = mode == "Video Interview"
        avatar_ready, avatar_message = avatar_status() if video_mode else (True, "")
        groq_ready, groq_message = groq_status()
        if not groq_ready:
            st.error(groq_message)
        elif video_mode and not avatar_ready:
            st.error(avatar_message)
            st.caption("Configure the missing values in .env, restart Streamlit, and try again. Video mode will not silently switch to text.")
        else:
            st.session_state.session["interview_mode"] = "video" if video_mode else "text"
            with st.spinner("Preparing a balanced interview question plan..."):
                try:
                    questions = st.session_state.session.get("questions") or generate_questions(
                        st.session_state.session["target_role"],
                        st.session_state.session["resume_summary"],
                        8,
                    )
                    st.session_state.session["questions"] = questions
                    if video_mode:
                        agent = create_managed_agent(
                            st.session_state.session["candidate_name"],
                            st.session_state.session["target_role"],
                            st.session_state.session["resume_summary"],
                            questions,
                        )
                        st.session_state.session["bey_agent_id"] = agent["agent_id"]
                        st.session_state.session["bey_agent_url"] = agent["agent_url"]
                    st.session_state.current_index = 0
                    st.session_state.submitted_for_index = None
                    st.session_state.interview_started = True
                    st.session_state.step = 5
                    st.rerun()
                except Exception as exc:
                    st.error(f"Could not prepare the interview: {exc}")

elif step == 5:
    session = st.session_state.session
    if session["interview_mode"] == "video":
        _render_video_interview(session)
        st.stop()

    questions = session["questions"]
    index = st.session_state.current_index

    if index >= len(questions):
        st.session_state.session["status"] = "completed"
        st.session_state.session["final_result"] = build_final_result(session["answers"])
        st.session_state.session["completed_at"] = datetime.datetime.now().isoformat(timespec="minutes")
        st.session_state.step = 6
        st.rerun()

    question = questions[index]
    st.markdown(f'<span class="step">Question {index + 1} of {len(questions)}</span>', unsafe_allow_html=True)
    progress = (index + 1) / len(questions)
    st.progress(progress)

    st.markdown('<div class="question-card">', unsafe_allow_html=True)
    st.markdown(f"### {question['question']}")
    st.caption(f"Category: {question['category'].replace('_', ' ').title()}")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("#### Your answer")
    answer_key = f"answer_{index}"
    answer = st.text_area(
        "Answer",
        key=answer_key,
        height=150,
        label_visibility="collapsed",
        placeholder="Type your answer here...",
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        submit_disabled = not answer.strip() or st.session_state.submitted_for_index == index
        if st.button("Submit answer", type="primary", use_container_width=True, disabled=submit_disabled):
            st.session_state.submitted_for_index = index
            try:
                with st.spinner("Evaluating answer..."):
                    evaluation = evaluate_answer(
                        question["question"],
                        answer.strip(),
                        session["target_role"],
                        question["category"],
                        session["resume_summary"],
                    )
            except (RuntimeError, ValueError) as exc:
                st.session_state.submitted_for_index = None
                st.error(f"Could not score this answer: {exc}")
                st.caption("Your answer is still in the box. Retry submission; the interview has not advanced.")
            else:
                session["answers"].append({
                    "question_id": question["question_id"],
                    "question": question["question"],
                    "answer_text": answer.strip(),
                    "category": question["category"],
                    "evaluation": evaluation,
                })
                st.session_state.current_index += 1
                st.session_state.submitted_for_index = None
                st.rerun()

    with col2:
        if st.button("End interview", use_container_width=True):
            st.session_state.session["status"] = "cancelled"
            st.session_state.session["final_result"] = build_final_result(session["answers"])
            st.session_state.session["completed_at"] = datetime.datetime.now().isoformat(timespec="minutes")
            st.session_state.step = 6
            st.rerun()

elif step == 6:
    session = st.session_state.session
    result = session["final_result"]

    st.markdown('<span class="step">Final score card</span>', unsafe_allow_html=True)
    if session["status"] == "cancelled":
        st.warning("This is a partial interview result.")
    st.subheader(f"Well done, {session['candidate_name']}!")

    m1, m2, m3 = st.columns(3)
    m1.metric("Overall score", f"{result['overall']}/100")
    m2.metric("Mode", session["interview_mode"].title())
    m3.metric("Questions answered", str(len(session["answers"])))

    st.markdown("### Category scores")
    category_columns = st.columns(2)
    for i, (category, score) in enumerate(result["category_scores"].items()):
        with category_columns[i % 2]:
            if score is None:
                st.markdown(f'<div class="metric-card"><b>{category}</b><br>Not meaningfully assessed</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="metric-card"><b>{category}</b><br><h2>{score}/100</h2></div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Strengths")
        st.write("\n".join(f"- {item}" for item in result["strengths"]) or "- Complete more answers to identify strengths.")
    with c2:
        st.markdown("### Areas to improve")
        st.write("\n".join(f"- {item}" for item in result["improvements"]) or "- No specific improvements identified.")

    st.markdown("### Recommended topics")
    st.write("\n".join(f"- {item}" for item in result["topics_to_study"]) or "- Continue practising the role fundamentals.")

    st.markdown("### Answer feedback")
    for item in result["answer_feedback"]:
        with st.expander(f"{item['question']} — {item['score']}/10"):
            st.markdown(f"**Your answer:** {item['answer']}")
            st.markdown(f"**Feedback:** {item['feedback']}")

    st.caption(
        f"Session {session['session_id']} • "
        f"{session.get('completed_at', datetime.datetime.now().isoformat(timespec='minutes'))}"
    )
    st.caption("This score is an indicative practice assessment, not a hiring decision.")

    if st.button("Start another interview", type="primary", use_container_width=True):
        reset_interview()
        st.rerun()