import streamlit as st


def extract_text_from_pdf(file) -> str:
    """Placeholder: will extract raw text from an uploaded PDF file."""
    raise NotImplementedError


def analyze_resume(resume_text: str):
    """Placeholder: will turn resume text into structured data and an AI summary."""
    raise NotImplementedError


st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

st.title("AI Resume Analyzer")
st.write(
    "Upload a PDF resume to extract candidate details, work experience, "
    "skills, education, and get an AI-generated summary."
)

uploaded_file = st.file_uploader("Upload a resume (PDF)", type=["pdf"])

if uploaded_file is not None:
    st.success(f"Received file: {uploaded_file.name}")
    st.info("Extraction and analysis are not implemented yet.")
