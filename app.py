import os
import tempfile
import streamlit as st
from index_docs import index_documents
from model import search
from qa import answer_question
from streamlit_lottie import st_lottie
import requests

# ---------- CONFIG ----------
st.set_page_config(
    page_title="📚 DocFinder AI - Your Local AI for Document Q&A)",
    layout="wide",
    page_icon="📘",
)


# ---------- LOAD ANIMATION ----------
def load_lottie(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()


lottie_ai = load_lottie("https://assets2.lottiefiles.com/packages/lf20_t24tpvcu.json")

# ---------- CUSTOM CSS ----------
st.markdown(
    """
    <style>
        html, body {
            background-color: #f7f9fc;
            font-family: "Inter", sans-serif;
        }
        .main-title {
            text-align: center;
            font-size: 2.8em;
            font-weight: 700;
            background: linear-gradient(90deg, #6a11cb, #2575fc);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .subtitle {
            text-align: center;
            color: #5f5f79;
            font-size: 1.1em;
            margin-bottom: 2em;
        }
        .stFileUploader {
            background-color: #fff;
            border: 2px dashed #6c63ff;
            padding: 1.5em;
            border-radius: 15px;
        }
        .stButton>button {
            background: linear-gradient(90deg, #6c63ff, #4a00e0);
            color: white;
            font-weight: 600;
            padding: 0.6em 1.5em;
            border-radius: 8px;
            border: none;
            transition: 0.3s ease;
        }
        .stButton>button:hover {
            transform: scale(1.05);
            background: linear-gradient(90deg, #4a00e0, #6c63ff);
        }
        .result-box {
            background-color: #fff;
            padding: 1.2em;
            border-left: 5px solid #6c63ff;
            border-radius: 10px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.05);
            margin-bottom: 1em;
        }
        .answer-box {
            background-color: #eef0ff;
            padding: 1.5em;
            border-radius: 10px;
            font-size: 1.2em;
            font-weight: 600;
            color: #333;
            box-shadow: 0 0 10px rgba(108, 99, 255, 0.3);
        }
    </style>
""",
    unsafe_allow_html=True,
)

# ---------- HEADER ----------
st.markdown(
    "<h1 class='main-title'>📚 DocFinder AI - Your Local AI for Document Q&A</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p class='subtitle'>Your Offline AI Document Assistant — Secure. Smart. Sleek.</p>",
    unsafe_allow_html=True,
)

# ---------- LAYOUT ----------
col1, col2 = st.columns([1, 2])

with col1:
    st_lottie(lottie_ai, height=250, key="docu")
    uploaded_files = st.file_uploader(
        "📤 Upload your documents (PDF, DOCX, TXT)",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True,
    )

with col2:
    if uploaded_files:
        with tempfile.TemporaryDirectory() as tmpdir:
            for f in uploaded_files:
                with open(os.path.join(tmpdir, f.name), "wb") as out:
                    out.write(f.read())

            st.success("✅ Documents uploaded successfully!")

            with st.spinner("🔍 Indexing your documents..."):
                index, chunks, filenames = index_documents(tmpdir)
            st.success("📚 Indexing complete!")

            st.markdown("### 🔎 Ask a question about your documents:")
            query = st.text_input(
                "",
                placeholder="e.g. What is Dhasneem Passionate about?",
                label_visibility="collapsed",
            )

            if st.button("💬 Ask Doc"):
                if query.strip():
                    with st.spinner("🤖 Thinking..."):
                        results = search(query, index, chunks, filenames)
                        context = " ".join([chunk for chunk, _ in results])
                        answer = answer_question(query, context)

                    st.markdown("### 🧠 Answer")
                    st.markdown(
                        f"<div class='answer-box'>{answer}</div>",
                        unsafe_allow_html=True,
                    )

                    st.markdown("### 🧾 Top Matches")
                    for text, fname in results:
                        st.markdown(
                            f"""
                            <div class='result-box'>
                                <b>📄 File:</b> <code>{fname}</code><br><br>
                                <i>{text}</i>
                            </div>
                        """,
                            unsafe_allow_html=True,
                        )
                else:
                    st.warning("⚠️ Please enter a question before clicking 'Ask'.")
    else:
        st.info("👆 Upload some documents to get started.")
