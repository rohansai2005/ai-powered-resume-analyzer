import os
import json
import streamlit as st
from pypdf import PdfReader
from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI-Powered Resume Analyzer", page_icon="📄", layout="wide")

class ResumeAnalysis(BaseModel):
    match_score: int = Field(description="ATS match percentage from 0 to 100")
    matching_skills: list[str] = Field(description="Skills present in both resume and job description")
    missing_skills: list[str] = Field(description="Important skills in JD missing from the resume")
    summary_feedback: str = Field(description="Concise overall evaluation of candidate fit")
    improvement_suggestions: list[str] = Field(description="Actionable bullet points to improve the resume")

def extract_text_from_pdf(uploaded_file) -> str:
    reader = PdfReader(uploaded_file)
    text = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text.append(page_text)
    return "\n".join(text)

def analyze_resume(resume_text: str, jd_text: str) -> dict:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Please set it in your .env file.")

    client = genai.Client(api_key=api_key)
    prompt = f"""
    You are an expert technical recruiter and ATS evaluator.
    Analyze the candidate's resume against the provided job description.
    Extract matching skills, missing skills, an overall match score (0-100), and concrete improvement suggestions.

    JOB DESCRIPTION:
    {jd_text}

    CANDIDATE RESUME:
    {resume_text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ResumeAnalysis,
            temperature=0.2,
        ),
    )
    return json.loads(response.text)

st.title("📄 AI-Powered Resume Analyzer & Skill Matcher")
st.markdown("Evaluate resume-to-job-description fit, identify skill gaps, and get structured ATS feedback using LLMs.")

col1, col2 = st.columns(2)
with col1:
    uploaded_resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
with col2:
    jd_input = st.text_area("Paste Job Description", height=220, placeholder="Paste the target job description here...")

if st.button("Analyze Resume", type="primary"):
    if not uploaded_resume or not jd_input.strip():
        st.warning("Please upload a PDF resume and paste a job description.")
    else:
        with st.spinner("Analyzing resume against job requirements..."):
            try:
                resume_text = extract_text_from_pdf(uploaded_resume)
                result = analyze_resume(resume_text, jd_input)

                st.divider()
                st.metric(label="ATS Match Score", value=f"{result['match_score']}%")
                st.info(result["summary_feedback"])

                res_col1, res_col2 = st.columns(2)
                with res_col1:
                    st.subheader("✅ Matching Skills")
                    for skill in result["matching_skills"]:
                        st.markdown(f"- {skill}")
                with res_col2:
                    st.subheader("⚠️ Missing Skills")
                    for skill in result["missing_skills"]:
                        st.markdown(f"- {skill}")

                st.subheader("💡 Actionable Improvement Suggestions")
                for tip in result["improvement_suggestions"]:
                    st.markdown(f"- {tip}")

            except Exception as e:
                st.error(f"Error during analysis: {e}")