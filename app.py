import streamlit as st
from onboarding_agent import app, onboarding_chat_node
from document_loader import load_document
import re

# -------------------------------
# PAGE CONFIG
# -------------------------------

st.set_page_config(
    page_title="TDS Onboarding Copilot",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# CUSTOM CSS
# -------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

.main-title{
    font-size:42px;
    font-weight:700;
    color:#2E86DE;
    margin-bottom:0px;
}

.subtitle{
    font-size:18px;
    color:gray;
    margin-bottom:30px;
}

.stButton>button{
    width:100%;
    border-radius:10px;
    height:50px;
    font-size:16px;
    font-weight:600;
}

div[data-testid="stVerticalBlock"] div:has(> div[data-testid="stMarkdownContainer"]){
    border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# HELPER
# -------------------------------

def clean(text):
    if text is None:
        return ""
    text = text.replace("<br>", "\n")
    text = re.sub(r"<.*?>", "", text)
    return text

# -------------------------------
# HEADER
# -------------------------------

st.markdown('<div class="main-title">🎓 TDS Onboarding Copilot</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">AI-powered onboarding assistant for Trainee Decision Scientists</div>',
    unsafe_allow_html=True
)

# -------------------------------
# SIDEBAR
# -------------------------------

with st.sidebar:

    st.header("⚙ Project Setup")

    project = st.text_input("Project Name")

    uploaded_file = st.file_uploader(
        "Upload KT Document",
        type=["pdf","docx","txt"]
    )

    generate = st.button("🚀 Generate Onboarding Package")

# -------------------------------
# GENERATE PACKAGE
# -------------------------------

if generate:

    if uploaded_file is None:

        st.error("Please upload a KT document.")

    else:

        with st.spinner("Reading KT document..."):

            kt = load_document(uploaded_file)

        with st.spinner("Generating onboarding package..."):

            result = app.invoke(
                {
                    "project_name": project,
                    "kt_document": kt,

                    "project_summary":"",
                    "learning_plan":"",
                    "quiz":"",
                    "quiz_answers":"",
                    "knowledge_gaps":"",
                    "mentor_questions":"",
                    "readiness_score":""
                }
            )

        st.session_state.result = result
        st.session_state.kt = kt

# -------------------------------
# DISPLAY PACKAGE
# -------------------------------

if "result" in st.session_state:

    result = st.session_state.result

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "📄 Project Summary",
        "🎯 Learning Plan",
        "📝 Quiz",
        "📊 Evaluation",
        "💬 Onboarding Copilot"
    ]
)

    # -----------------------

    with tab1:

        st.container(border=True)

        st.markdown(clean(result["project_summary"]))

    # -----------------------

    with tab2:

        st.container(border=True)

        st.markdown(clean(result["learning_plan"]))

    # -----------------------

    with tab3:

        st.markdown(clean(result["quiz"]))

        st.divider()

        st.subheader("Answer the Quiz")

        answers = ""

        for i in range(10):

            ans = st.text_input(
                f"Answer {i+1}",
                key=f"answer_{i}"
            )

            answers += f"{i+1}. {ans}\n"

        if st.button("Evaluate My Readiness"):

            with st.spinner("Evaluating your responses..."):

                final = app.invoke(
                    {
                        "project_name": project,
                        "kt_document": st.session_state.kt,

                        "project_summary":result["project_summary"],
                        "learning_plan":result["learning_plan"],
                        "quiz":result["quiz"],

                        "quiz_answers":answers,

                        "knowledge_gaps":"",
                        "mentor_questions":"",
                        "readiness_score":""
                    }
                )

            st.session_state.final = final

            st.rerun()

    # -----------------------

    with tab4:

        if "final" not in st.session_state:

            st.info("Complete the quiz to view your onboarding evaluation.")

        else:

            final = st.session_state.final

            st.subheader("📊 Readiness Report")

            score_text = clean(final["readiness_score"])

            st.success(score_text)

            score_match = re.search(r'(\d{1,3})', score_text)

            if score_match:

                score = int(score_match.group(1))

                score = max(0,min(score,100))

                st.progress(score/100)

                st.metric("Readiness", f"{score}%")

            col1,col2 = st.columns(2)

            with col1:

                st.subheader("⚠ Knowledge Gaps")

                st.warning(clean(final["knowledge_gaps"]))

            with col2:

                st.subheader("💬 Questions for your Mentor")

                st.info(clean(final["mentor_questions"]))
    
    with tab5:

        st.subheader("💬 Ask Your Onboarding Copilot")

        if "chat_history" not in st.session_state:
            st.session_state.chat_history = ""

        question = st.chat_input(
            "Ask anything about the project..."
        )

        if question:

            with st.spinner("Thinking..."):

                final = st.session_state.get(
                    "final",
                    {
                        "knowledge_gaps": "",
                        "readiness_score": ""
                    }
                )

                response = onboarding_chat_node(
                    {
                        "project_name": project,
                        "kt_document": st.session_state.kt,

                        "project_summary": result["project_summary"],
                        "learning_plan": result["learning_plan"],
                        "quiz": result["quiz"],
                        "quiz_answers": "",

                        "knowledge_gaps": final["knowledge_gaps"],
                        "mentor_questions": "",
                        "readiness_score": final["readiness_score"],

                        "chat_history": st.session_state.chat_history,
                        "chat_response": question
                    }
                )

                st.session_state.chat_history = response["chat_history"]

        if st.session_state.chat_history:

            lines = st.session_state.chat_history.strip().split("\n")

            for line in lines:

                if line.startswith("User:"):

                    with st.chat_message("user"):
                        st.write(line.replace("User:", "").strip())

                elif line.startswith("Assistant:"):

                    with st.chat_message("assistant"):
                        st.write(line.replace("Assistant:", "").strip())