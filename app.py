
import streamlit as st
import html
import sys
from pathlib import Path

# --------------------------------------------------
# PROJECT SETUP
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"

sys.path.append(str(SRC_DIR))

from generate import generate_answer, generate_without_rag
from retrieve import retrieve_documents
from ingest import ingest_single_pdf, ingest_documents

DATA_DIR = BASE_DIR / "data"

# --------------------------------------------------
# AUTOMATIC KNOWLEDGE BASE INITIALIZATION
# --------------------------------------------------

@st.cache_resource
def initialize_knowledge_base():
    ingest_documents()
    return True


with st.spinner("Initializing research knowledge base..."):
    initialize_knowledge_base()


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# SUNSET CORAL THEME
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

/* Main application */

.stApp {
    background: #FFF7F1 !important;
    color: #49352E !important;
    font-family: 'DM Sans', sans-serif;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #FBE5D8 !important;
    border-right: 1px solid #F1D2C2;
}

[data-testid="stSidebar"] * {
    color: #49352E !important;
}

/* Headings */

.main-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.7rem;
    font-weight: 700;
    color: #49352E;
    margin-bottom: 0.2rem;
}

.subtitle {
    color: #A17E70 !important;
    font-size: 1rem;
    margin-bottom: 1.8rem;
}

h1, h2, h3 {
    color: #49352E !important;
}

/* Knowledge base cards */

.info-card {
    background: #FBE5D8;
    color: #49352E;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #F1D2C2;
    margin-bottom: 12px;
}

/* Buttons */

.stButton > button {
    background: #C66B4E !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px;
    padding: 0.55rem 1.2rem;
    font-weight: 600;
}

.stButton > button:hover {
    background: #A9553D !important;
    color: #FFFFFF !important;
}

/* Welcome message */

.welcome-card {
    background: #FBE5D8 !important;
    color: #49352E !important;
    border: 1px solid #F1D2C2;
    border-radius: 14px;
    padding: 18px;
    font-size: 16px;
    line-height: 1.7;
    margin: 15px 0;
}

/* Chat messages */

[data-testid="stChatMessage"] {
    background: #FFFCFA !important;
    color: #49352E !important;
    border: 1px solid #F1D2C2 !important;
    border-radius: 14px !important;
    padding: 15px !important;
    margin-bottom: 12px !important;
}

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] strong {
    color: #49352E !important;
}

/* Chat input */

[data-testid="stBottom"] {
    background: #FFF7F1 !important;
}

[data-testid="stBottom"] > div {
    background: #FFF7F1 !important;
}

[data-testid="stChatInput"] {
    background: #FFFCFA !important;
    border: 1px solid #DDA58F !important;
    border-radius: 12px !important;
}

[data-testid="stChatInput"] > div {
    background: #FFFCFA !important;
}

[data-testid="stChatInput"] textarea {
    background: #FFFCFA !important;
    color: #49352E !important;
    -webkit-text-fill-color: #49352E !important;
    caret-color: #C66B4E !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #A17E70 !important;
    -webkit-text-fill-color: #A17E70 !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] button {
    background: #C66B4E !important;
    color: #FFFFFF !important;
}

/* Other input fields */

div[data-baseweb="input"] input {
    background: #FFFCFA !important;
    color: #49352E !important;
    -webkit-text-fill-color: #49352E !important;
}

/* Alerts */

[data-testid="stAlert"] {
    background: #FFF0E8 !important;
    border: 1px solid #DDA58F !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] *,
[data-testid="stAlert"] p {
    color: #49352E !important;
    -webkit-text-fill-color: #49352E !important;
}

/* Captions */

.stCaption,
[data-testid="stCaptionContainer"] {
    color: #A17E70 !important;
}

/* Expanders */

[data-testid="stExpander"] {
    background: #FFFCFA !important;
    border: 1px solid #F1D2C2 !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] summary {
    color: #49352E !important;
}

/* PDF uploader */

[data-testid="stFileUploader"] {
    background: #FFFCFA !important;
    border: 1px solid #DDA58F !important;
    border-radius: 12px !important;
    padding: 10px !important;
}

[data-testid="stFileUploader"] section,
[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] {
    background: #FFFCFA !important;
}

/* Uploader labels and helper text */

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] small {
    color: #49352E !important;
    -webkit-text-fill-color: #49352E !important;
}

/* Upload button */

[data-testid="stFileUploader"] button,
[data-testid="stFileUploader"] button[kind="secondary"] {
    background: #C66B4E !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #C66B4E !important;
    border-radius: 8px !important;
    opacity: 1 !important;
}

[data-testid="stFileUploader"] button *,
[data-testid="stFileUploader"] button p,
[data-testid="stFileUploader"] button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

[data-testid="stFileUploader"] button:hover {
    background: #A9553D !important;
    border-color: #A9553D !important;
}

/* Upload icon */

[data-testid="stFileUploader"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

/* Selected PDF file */

[data-testid="stFileUploaderFile"] {
    background: #FBE5D8 !important;
    border: 1px solid #DDA58F !important;
    border-radius: 8px !important;
}

[data-testid="stFileUploaderFile"] *,
[data-testid="stFileUploader"] [data-testid="stFileUploaderFileName"] {
    color: #49352E !important;
    -webkit-text-fill-color: #49352E !important;
}

/* Upload status messages */

[data-testid="stAlert"] {
    background: #FFF0E8 !important;
    border: 1px solid #DDA58F !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] *,
[data-testid="stAlert"] p {
    color: #49352E !important;
    -webkit-text-fill-color: #49352E !important;
}

/* Footer */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        "<h1 style='font-family:Playfair Display; "
        "font-size:27px;'>📚 Research Assistant</h1>",
        unsafe_allow_html=True
    )

    st.caption("Your intelligent research companion")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Research Assistant", "RAG vs Non-RAG"],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### Knowledge Base")

    pdf_files = sorted(DATA_DIR.glob("*.pdf"), key=lambda p: p.name.lower())

    if pdf_files:
        st.caption(f"{len(pdf_files)} document(s) available")

        for pdf_file in pdf_files:
            display_name = (
                pdf_file.stem.replace("_", " ").replace("-", " ").title()
            )

            st.markdown(
                f"""
                <div class="info-card">
                    <b>PDF: {html.escape(display_name)}</b><br>
                    <small>{html.escape(pdf_file.name)}</small>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.info("No research PDFs have been added yet.")

    st.divider()

    # PDF UPLOAD SECTION
    # --------------------------------------------------

    st.markdown("### 📤 Add Research PDF")

    uploaded_pdf = st.file_uploader(
        "Upload a PDF document",
        type=["pdf"],
        help="Upload a research paper to add it to your knowledge base.",
        max_upload_size=20,
        key="research_pdf_uploader"
    )

    if uploaded_pdf is not None:

        st.caption(f"Selected: {uploaded_pdf.name}")

        if st.button(
            "➕ Add to Knowledge Base",
            use_container_width=True
        ):

            file_path = None

            try:

                safe_name = Path(uploaded_pdf.name).name

                if uploaded_pdf.size > 20 * 1024 * 1024:

                    st.markdown("""
                    <div style="
                        background-color: #FFF0E8;
                        color: #49352E;
                        border: 1px solid #C66B4E;
                        border-radius: 12px;
                        padding: 14px;
                        margin-top: 10px;
                        font-size: 14px;
                        font-weight: 500;
                    ">
                        ⚠️ PDF size must be 20 MB or less.
                    </div>
                    """, unsafe_allow_html=True)

                else:

                    file_path = DATA_DIR / safe_name

                    if file_path.exists():

                        st.markdown("""
                        <div style="
                            background-color: #FFF0E8;
                            color: #49352E;
                            border: 1px solid #C66B4E;
                            border-radius: 12px;
                            padding: 14px;
                            margin-top: 10px;
                            font-size: 14px;
                            font-weight: 500;
                        ">
                            ⚠️ A PDF with this filename already exists.
                            Please rename your file before uploading.
                        </div>
                        """, unsafe_allow_html=True)

                    else:

                        with st.spinner(
                            "Processing PDF and creating embeddings..."
                        ):

                            DATA_DIR.mkdir(
                                parents=True,
                                exist_ok=True
                            )

                            with open(file_path, "wb") as file:
                                file.write(uploaded_pdf.getbuffer())

                            result = ingest_single_pdf(file_path)

                        st.success(
                            f"Successfully added {result['filename']}! "
                            f"{result['pages']} pages and "
                            f"{result['chunks']} chunks indexed."
                        )

                        st.rerun()

            except Exception as error:

                if file_path is not None and file_path.exists():
                    file_path.unlink()

                st.error(f"Could not process PDF: {error}")

    st.divider()

    st.caption(
        "Powered by ChromaDB • Sentence Transformers • Gemini"
    )


# --------------------------------------------------
# RESEARCH ASSISTANT PAGE
# --------------------------------------------------

if page == "Research Assistant":

    st.markdown(
        '<div class="main-title">Your Research Space</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Ask questions, explore research papers, and discover insights '
        'from your knowledge base.'
        '</div>',
        unsafe_allow_html=True
    )

    # Initialize conversation history

    if "messages" not in st.session_state:
        st.session_state.messages = []

    col1, col2 = st.columns([5, 1])

    with col1:
        st.markdown("### 💬 Research Conversation")

    with col2:

        if st.button("Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    # Welcome card

    if not st.session_state.messages:

        st.markdown("""
        <div class="welcome-card">
            Hello! I'm your AI Research Assistant.<br>
            Ask me anything about the research papers in my knowledge base.
        </div>
        """, unsafe_allow_html=True)

    # Display conversation history

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            if message.get("error"):
                st.error(message["content"])
            else:
                st.markdown(message["content"])

            if message.get("sources"):

                with st.expander("📚 View Retrieved Sources"):

                    for index, doc in enumerate(message["sources"], 1):

                        st.markdown(
                            f"**Source {index}: {doc['source']}** "
                            f"— Page {doc['page']}"
                        )

                        st.write(doc["text"])
                        st.divider()

    # Chat input

    question = st.chat_input(
        "Ask something about your research papers..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        try:

            with st.spinner(
                "Searching documents and generating your answer..."
            ):

                answer = generate_answer(question)

                documents = retrieve_documents(
                    question,
                    top_k=3
                )

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": documents
            })

        except Exception as error:

            st.session_state.messages.append({
                "role": "assistant",
                "content": f"Something went wrong: {error}",
                "sources": [],
                "error": True
            })

        st.rerun()


# --------------------------------------------------
# RAG VS NON-RAG COMPARISON PAGE
# --------------------------------------------------

elif page == "RAG vs Non-RAG":

    st.markdown(
        '<div class="main-title">RAG vs Non-RAG ⚖️</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Understand how retrieval-augmented generation '
        'improves document-based answers.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Enter a question to compare")

    question = st.text_input(
        "Your question",
        placeholder="Example: What is self-attention in Transformers?",
        key="comparison_question"
    )

    if st.button("Compare Answers", use_container_width=True):

        if not question.strip():

            st.warning("Please enter a question first.")

        else:

            try:

                with st.spinner("Generating and comparing answers..."):

                    answer_without_rag = generate_without_rag(question)

                    answer_with_rag = generate_answer(question)

                    documents = retrieve_documents(
                        question,
                        top_k=3
                    )

                st.session_state.comparison = {
                    "without_rag": answer_without_rag,
                    "with_rag": answer_with_rag,
                    "sources": documents
                }

            except Exception as error:

                st.error(f"Unable to complete comparison: {error}")

    # Display comparison results

    if "comparison" in st.session_state:

        result = st.session_state.comparison

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### 🌐 Without RAG")
            st.caption("General knowledge from the language model")

            st.markdown(
                f"<div class='info-card'>"
                f"{result['without_rag']}"
                f"</div>",
                unsafe_allow_html=True
            )

        with col2:

            st.markdown("### 📚 With RAG")
            st.caption("Answer generated using retrieved documents")

            st.markdown(
                f"<div class='info-card'>"
                f"{result['with_rag']}"
                f"</div>",
                unsafe_allow_html=True
            )

        if result["sources"]:

            st.markdown("### Retrieved Research Sources")

            for index, doc in enumerate(result["sources"], 1):

                with st.expander(
                    f"Source {index}: {doc['source']} — Page {doc['page']}"
                ):

                    st.write(doc["text"])


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#A17E70; padding:15px;">
        Built for smarter research<br>
        <small>Retrieval-Augmented Generation • ChromaDB • Gemini</small>
    </div>
    """,
    unsafe_allow_html=True
)
