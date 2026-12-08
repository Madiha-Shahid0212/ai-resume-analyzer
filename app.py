import pdfplumber
import streamlit as st


def extract_pdf_text(uploaded_file) -> str:
    """Extract and combine text from every page of an uploaded PDF."""
    pages_text = []
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                pages_text.append(page_text)
    return "\n".join(pages_text)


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

if uploaded_file is not None and st.button("Extract Text"):
    try:
        extracted_text = extract_pdf_text(uploaded_file)
    except Exception:
        st.error(
            "Could not read this PDF. It may be corrupted or password-protected."
        )
    else:
        if extracted_text.strip():
            with st.expander("Preview extracted text"):
                st.text(extracted_text)
        else:
            st.warning(
                "No readable text found. Please upload a text-based PDF "
                "(not a scanned image)."
            )
