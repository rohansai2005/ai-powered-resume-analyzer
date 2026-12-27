# 📄 AI-Powered Resume Analyzer & Skill Matcher

An end-to-end Generative AI application built with *Python, **Streamlit, and **Gemini LLM APIs* that evaluates candidate resumes against job descriptions, calculates ATS match scores, identifies skill gaps, and generates actionable improvement suggestions using structured JSON outputs.

## 🚀 Key Features
- *PDF Resume Extraction:* Automatically parses and extracts clean text from multi-page PDF resumes using pypdf.
- *Structured LLM Evaluation:* Uses prompt engineering and Pydantic schemas to enforce reliable JSON responses from the Gemini API.
- *Skill Gap Analysis:* Separates matching skills from missing JD requirements for quick optimization.
- *Actionable Feedback:* Provides tailored bullet-point recommendations to improve resume alignment.

## 🛠️ Tech Stack
- *Language:* Python
- *Frontend UI:* Streamlit
- *AI / LLM:* Google GenAI SDK (gemini-3.5-flash-lite), Prompt Engineering, Structured Outputs (JSON Schema)
- *Data Parsing & Validation:* PyPDF, Pydantic, python-dotenv

## ⚙️ Setup & Run Locally

1. *Clone the repository*
   ```bash
   git clone https://github.com/rohansai2005/ai-powered-resume-analyzer.git
   cd AI-Powered-Resume-Analyzer