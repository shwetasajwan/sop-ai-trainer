import streamlit as st
from groq import Groq
import PyPDF2
import io
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ---------- Helper Functions ----------

def extract_text_from_pdf(uploaded_file):
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() or ""
    return text

def extract_text_from_txt(uploaded_file):
    return uploaded_file.read().decode("utf-8")

def process_sop(sop_text, difficulty):
    prompt = f"""
You are an expert training content creator. Analyze the following SOP document and generate structured training material at {difficulty} level.

SOP DOCUMENT:
{sop_text}

Generate the following in a clean, structured format:

## 1. STRUCTURED SUMMARY
Provide 5-7 key points summarizing the SOP in simple language. Each point should start with a bold keyword.

## 2. STEP-BY-STEP TRAINING CONTENT
Break down the SOP into clear, numbered training steps. Each step should have:
- **Step title** (bold)
- What to do (in simple language suited for {difficulty} level)
- Why it matters (1 line)

## 3. EVALUATION QUESTIONS
Generate 5 quiz questions at {difficulty} level. For each question provide:
- Question
- A) option
- B) option
- C) option
- D) option
- **Correct answer**: X) answer

## 4. SOP IMPROVEMENT SUGGESTIONS
Review the SOP critically and provide:
- 3 things that are done well in this SOP
- 3 specific gaps or weaknesses found
- 3 actionable recommendations to improve this SOP

Keep the tone professional but simple. Focus on practical understanding.
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=3000
    )
    return response.choices[0].message.content

def parse_sections(result):
    sections = {"summary": "", "training": "", "quiz": "", "improvements": ""}
    parts = result.split("##")
    for part in parts:
        part = part.strip()
        if "STRUCTURED SUMMARY" in part:
            sections["summary"] = part.replace("1. STRUCTURED SUMMARY", "").strip()
        elif "STEP-BY-STEP TRAINING" in part:
            sections["training"] = part.replace("2. STEP-BY-STEP TRAINING CONTENT", "").strip()
        elif "EVALUATION QUESTIONS" in part:
            sections["quiz"] = part.replace("3. EVALUATION QUESTIONS", "").strip()
        elif "SOP IMPROVEMENT" in part:
            sections["improvements"] = part.replace("4. SOP IMPROVEMENT SUGGESTIONS", "").strip()
    return sections

# ---------- Streamlit UI ----------

st.set_page_config(
    page_title="SOP → AI Training System",
    page_icon="📋",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.metric-card {
    background-color: #f0f2f6;
    border-radius: 10px;
    padding: 15px;
    text-align: center;
}
.tab-content {
    padding: 10px 0;
}
.quiz-question {
    background-color: #f8f9fa;
    border-left: 4px solid #667eea;
    padding: 15px;
    border-radius: 5px;
    margin-bottom: 15px;
}
.improvement-card {
    background-color: #f8f9fa;
    border-radius: 8px;
    padding: 15px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("📋 SOP → AI Training System")
st.markdown("*Upload any SOP document and instantly generate structured training content, quizzes & improvement suggestions*")
st.divider()

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")

    difficulty = st.selectbox(
        "🎯 Training Difficulty Level",
        ["Beginner", "Intermediate", "Expert"],
        index=1,
        help="Adjusts complexity of training steps and quiz questions"
    )

    st.divider()
    st.header("ℹ️ How to use")
    st.markdown("""
    1. Select difficulty level
    2. Upload your SOP (PDF or TXT)
    3. Click **Generate Training Content**
    4. Review all 4 tabs
    5. Download your results
    """)
    st.divider()
    st.markdown("**Supported formats:** PDF, TXT")
    st.caption("Built for Nutrabay AI Internship Assessment")

# File Upload
st.subheader("📁 Upload SOP Document")
uploaded_file = st.file_uploader(
    "Choose a PDF or TXT file",
    type=["pdf", "txt"],
    help="Upload your Standard Operating Procedure document"
)

# Extract text
sop_text = ""
if uploaded_file:
    if uploaded_file.type == "application/pdf":
        sop_text = extract_text_from_pdf(uploaded_file)
    else:
        sop_text = extract_text_from_txt(uploaded_file)

    # SOP Stats
    word_count = len(sop_text.split())
    char_count = len(sop_text)
    page_estimate = max(1, round(word_count / 300))

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📄 File", uploaded_file.name[:20])
    with col2:
        st.metric("🔤 Words", f"{word_count:,}")
    with col3:
        st.metric("🔢 Characters", f"{char_count:,}")
    with col4:
        st.metric("📑 Est. Pages", page_estimate)

    with st.expander("👁️ Preview extracted text"):
        st.text_area("SOP Content", sop_text, height=150)

    st.success(f"✅ **{uploaded_file.name}** uploaded successfully at **{difficulty}** difficulty level")

# Generate Button
st.divider()
if sop_text:
    if st.button("🚀 Generate Training Content", type="primary", use_container_width=True):
        with st.spinner(f"🤖 Analyzing SOP and generating {difficulty}-level training material..."):
            result = process_sop(sop_text, difficulty)
            sections = parse_sections(result)

        st.divider()
        st.subheader("📚 Generated Training Material")
        st.caption(f"Difficulty: **{difficulty}** | Generated from: **{uploaded_file.name}**")

        # 4 Tabs
        tab1, tab2, tab3, tab4 = st.tabs([
            "📌 Summary",
            "🪜 Training Steps",
            "❓ Quiz Questions",
            "💡 SOP Improvements"
        ])

        with tab1:
            st.markdown("### Key Takeaways")
            st.markdown(sections["summary"] if sections["summary"] else result)

        with tab2:
            st.markdown("### Step-by-Step Training Guide")
            st.markdown(sections["training"] if sections["training"] else "See full output below")

        with tab3:
            st.markdown("### Evaluation Questions")
            st.caption(f"Difficulty: {difficulty} | 5 Questions")
            if sections["quiz"]:
                # Split into individual questions
                questions = sections["quiz"].split("\n\n")
                for i, q in enumerate(questions):
                    if q.strip():
                        st.markdown(f"""
<div class="quiz-question">
{q.strip()}
</div>
""", unsafe_allow_html=True)
            else:
                st.markdown(result)

        with tab4:
            st.markdown("### SOP Quality Review & Recommendations")
            st.caption("AI-powered analysis of your SOP's strengths, gaps, and improvement areas")
            if sections["improvements"]:
                st.markdown(sections["improvements"])
            else:
                st.info("Improvement suggestions are included in the full download below.")

        # Download
        st.divider()
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="⬇️ Download Full Training Content (.txt)",
                data=result,
                file_name=f"training_content_{difficulty.lower()}.txt",
                mime="text/plain",
                use_container_width=True
            )
        with col2:
            # Generate a clean report for download
            report = f"""SOP AI TRAINING SYSTEM - GENERATED REPORT
Difficulty Level: {difficulty}
Source File: {uploaded_file.name}
Word Count: {word_count} words
{'='*60}

{result}

{'='*60}
Generated by SOP → AI Training System
Built for Nutrabay AI Internship Assessment
"""
            st.download_button(
                label="⬇️ Download Full Report (.txt)",
                data=report,
                file_name=f"sop_training_report_{difficulty.lower()}.txt",
                mime="text/plain",
                use_container_width=True
            )

else:
    st.info("👆 Please upload an SOP document to get started")