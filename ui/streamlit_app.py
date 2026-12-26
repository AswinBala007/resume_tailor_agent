import streamlit as st
from resume_tailor.crew import ResumeTailor

st.set_page_config(page_title="Resume Tailoring Agent",layout="wide")

# Header
st.markdown("""
<h1 style='text-align: center;'>📄 Resume Tailor Agent</h1>
<p style='text-align: center; color: gray; font-size: 1.1em;'>Paste your job description → Get career guidance, skill gaps, and a tailored resume in seconds.</p>
<hr>
""", unsafe_allow_html=True)

# Input section
st.subheader("📥 Input")

col1, col2 = st.columns(2)
with col1:
    job_description = st.text_area("Job Description *", height=250, placeholder="Paste the desired job's description here (required)...")
with col2:
    resume = st.text_area("Your Resume (Optional)", height=250, placeholder="Paste your resume here — leave empty if you don't have one yet...")

col3, col4, col5 = st.columns(3)
with col3:
    years_experience = st.number_input("Years of Experience *", min_value=0, max_value=40, value=3)
with col4:
    expertise_level = st.selectbox("Expertise Level *", ["Fresher", "Junior", "Mid-Level", "Senior", "Lead", "Architect"])
with col5:
    st.markdown("<br>", unsafe_allow_html=True)
    analyze_btn = st.button("🚀 Analyze", type="primary", use_container_width=True)

# Info box
if not job_description:
    st.info("💡 **Tip:** Even without a resume, you'll get JD analysis, key technologies, and a career path to follow.")

# Process
if analyze_btn:
    if not job_description:
        st.error("⚠️ Please paste the job description to continue.")
    else:
        st.divider()
        st.subheader("📊 Analysis Results")
        with st.spinner("🤖 Agent is analyzing... this takes about 30 seconds."):
            inputs = {
                "job_description": job_description,
                "resume": resume if resume else "Not provided",
                "years_experience": str(years_experience),
                "expertise_level": expertise_level,
            }
            result = ResumeTailor().crew().kickoff(inputs=inputs)

        st.success("✅ Analysis complete!")
        st.markdown(result.raw)

        # Download button
        st.download_button(
            label="📥 Download Results",
            data=result.raw,
            file_name="resume_analysis.md",
            mime="text/markdown",
        )

# Footer
st.divider()
st.markdown("""
<p style='text-align: center; color: gray; font-size: 0.85em;'>
Built with CrewAI + Ollama</a>
</p>
""", unsafe_allow_html=True)