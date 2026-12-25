"""Local Streamlit interface for the email assistant MVP."""

from __future__ import annotations

import os

import streamlit as st
from dotenv import load_dotenv

from email_assistant import EmailAssistantError, process_email


load_dotenv(override=True)

st.set_page_config(
    page_title="Email Assistant",
    page_icon="✉",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    :root {
        --ink: #172620;
        --muted: #64736b;
        --paper: #f3f6f2;
        --line: #d7dfd9;
        --green: #245c45;
        --mint: #b7edcf;
        --coral: #c76146;
    }
    .stApp {
        color: var(--ink);
        background-color: var(--paper);
        background-image:
            linear-gradient(rgba(36, 92, 69, .035) 1px, transparent 1px),
            linear-gradient(90deg, rgba(36, 92, 69, .035) 1px, transparent 1px);
        background-size: 28px 28px;
    }
    .block-container {
        max-width: 1240px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    [data-testid="stSidebar"] {
        background: #e8eee9;
        border-right: 1px solid var(--line);
    }
    .eyebrow {
        color: var(--coral);
        font-family: Consolas, monospace;
        font-size: .76rem;
        font-weight: 700;
        letter-spacing: .08em;
        text-transform: uppercase;
    }
    .masthead {
        padding: 1.35rem 1.6rem 1.5rem;
        margin-bottom: 1.35rem;
        color: #f3f6f2;
        background: linear-gradient(115deg, #173329, #285b46);
        border-radius: 6px;
        border-bottom: 4px solid #e17a5d;
    }
    .masthead h1 {
        margin: .45rem 0 .35rem;
        color: #f3f6f2;
        font-family: Georgia, serif;
        font-size: clamp(2rem, 5vw, 3rem);
        font-weight: 500;
        letter-spacing: 0;
        line-height: 1.08;
    }
    .masthead p {
        margin: 0;
        color: #c7d8ce;
        font-size: .95rem;
    }
    .section-label {
        color: var(--muted);
        font-family: Consolas, monospace;
        font-size: .77rem;
        font-weight: 700;
        letter-spacing: .04em;
        text-transform: uppercase;
    }
    div[data-testid="stTextArea"] textarea {
        background: rgba(255, 255, 255, .88);
        border-color: var(--line);
        border-radius: 5px;
        line-height: 1.55;
    }
    div[data-testid="stTextArea"] textarea:focus {
        border-color: var(--green);
        box-shadow: 0 0 0 1px var(--green);
    }
    div.stButton > button[kind="primary"] {
        color: #fff;
        background: var(--green);
        border-color: var(--green);
        border-radius: 4px;
        min-height: 2.8rem;
        font-weight: 650;
    }
    div.stButton > button {
        border-radius: 4px;
    }
    .status-line {
        color: var(--muted);
        font-family: Consolas, monospace;
        font-size: .78rem;
    }
    @media (max-width: 700px) {
        .block-container { padding: 1rem 1rem 2rem; }
        .masthead { padding: 1.1rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "email_text" not in st.session_state:
    st.session_state.email_text = ""
if "result_text" not in st.session_state:
    st.session_state.result_text = ""

with st.sidebar:
    st.markdown('<div class="eyebrow">Workspace settings</div>', unsafe_allow_html=True)
    task = st.segmented_control(
        "Action",
        options=["Summarize", "Draft a reply"],
        default="Summarize",
        key="task",
       
    )
    tone = st.selectbox(
        "Reply tone",
        ["Professional", "Warm", "Direct", "Friendly"],
        disabled=task != "Draft a reply",
    )
    groq_api_key = os.getenv("GROQ_API_KEY")
    if groq_api_key:
        st.success("Groq AI mode selected")
        st.caption("AI access is configured locally. Email text is sent only when you generate a result.")
    else:
        st.info("Offline demo mode")
        st.caption("No email leaves this app in offline demo mode. Configure AI access in the local .env file.")
    st.divider()
    st.caption("This MVP does not connect to Gmail or send messages.")

st.markdown(
    """
    <div class="masthead">
      <div class="eyebrow" style="color:#b7edcf">MAIL DESK / LOCAL WORKSPACE</div>
      <h1>Email assistant</h1>
      <p>Review an email, create a summary or prepare a reply for your own review.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

incoming_column, result_column = st.columns(2, gap="large")

with incoming_column:
    st.markdown('<div class="section-label">01 / Incoming email</div>', unsafe_allow_html=True)
    sample_column, generate_column = st.columns([1, 1.4])
    with sample_column:
        if st.button("Load sample", use_container_width=True):
            st.session_state.email_text = (
                "Hi,\n\nCould you send me the project update before our meeting on Friday? "
                "Please include the current timeline and any open questions.\n\nThanks,\nJordan"
            )
            st.rerun()
    email_text = st.text_area(
        "Paste email text",
        key="email_text",
        height=330,
        max_chars=15_000,
        placeholder="Paste the email you want help with...",
        label_visibility="collapsed",
    )
    with generate_column:
        generate = st.button("Generate result", type="primary", use_container_width=True)
    st.caption(f"{len(email_text):,} / 15,000 characters")

with result_column:
    st.markdown('<div class="section-label">02 / Review and edit</div>', unsafe_allow_html=True)
    if generate:
        try:
            st.session_state.result_text = process_email(
                email_text=email_text,
                task=task or "Summarize",
                tone=tone,
                groq_api_key=groq_api_key.strip() or None,
            )
        except EmailAssistantError as error:
            st.error(str(error))

    st.text_area(
        "Generated result",
        key="result_text",
        height=330,
        placeholder="Your summary or editable reply will appear here.",
        label_visibility="collapsed",
    )
    if st.session_state.result_text:
        st.caption("Review the text above. It is not sent or saved to an email account.")

st.markdown(
    '<div class="status-line">LOCAL APP &nbsp; / &nbsp; MANUAL REVIEW REQUIRED &nbsp; / &nbsp; NO AUTO-SEND</div>',
    unsafe_allow_html=True,
)