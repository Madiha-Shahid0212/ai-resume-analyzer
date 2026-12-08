from typing import List, Optional

import pdfplumber
import streamlit as st
from pydantic import BaseModel, Field


def extract_pdf_text(uploaded_file) -> str:
    """Extract and combine text from every page of an uploaded PDF."""
    pages_text = []
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                pages_text.append(page_text)
    return "\n".join(pages_text)


class ContactDetails(BaseModel):
    """A candidate's basic contact information."""

    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None


class WorkExperience(BaseModel):
    """One job entry in a candidate's work history."""

    job_title: Optional[str] = None
    company: Optional[str] = None
    dates: Optional[str] = None
    responsibilities: List[str] = Field(default_factory=list)


class EducationEntry(BaseModel):
    """One qualification in a candidate's education history."""

    qualification: Optional[str] = None
    institution: Optional[str] = None
    dates: Optional[str] = None


class ResumeAnalysis(BaseModel):
    """The full structured result the AI will eventually produce for a resume."""

    contact: ContactDetails = Field(default_factory=ContactDetails)
    work_experience: List[WorkExperience] = Field(default_factory=list)
    technical_skills: List[str] = Field(default_factory=list)
    professional_skills: List[str] = Field(default_factory=list)
    education: List[EducationEntry] = Field(default_factory=list)
    summary: Optional[str] = None


def analyze_resume(resume_text: str) -> ResumeAnalysis:
    """Placeholder: will turn resume text into a ResumeAnalysis using an AI model."""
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
