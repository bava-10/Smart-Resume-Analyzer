import streamlit as st
import PyPDF2

st.title("📄 Smart Resume Analyzer AI")
st.markdown("### Analyze your resume and get smart feedback")

uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

skills = ["python", "machine learning", "data science", "sql", "ai", "communication", "projects"]

if uploaded_file:
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text = ""

    for page in pdf_reader.pages:
        text += page.extract_text()

    text = text.lower()

    st.subheader("📃 Resume Content Preview")
    st.write(text[:1000])

    found_skills = [s for s in skills if s in text]
    missing_skills = [s for s in skills if s not in text]

    score = int((len(found_skills) / len(skills)) * 10)

    st.subheader("📊 Resume Score")
    st.write(f"{score}/10")

    st.subheader("✅ Skills Found")
    st.write(found_skills if found_skills else "None detected")

    st.subheader("❌ Missing Skills")
    st.write(missing_skills)

    st.subheader("💡 Suggestions")
    if missing_skills:
        st.write(f"Consider adding: {', '.join(missing_skills[:3])}")
    else:
        st.write("Great! Your resume covers important skills.")