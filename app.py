from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from utils.parallel import run_parallel
from utils.report import generate_report

st.set_page_config(
    page_title="LLM Comparison Tool",
    layout="wide"

)

st.title("🤖 LLM Comparison Tool")
st.markdown(
    """
Compare **ChatGPT**, **Gemini**, **Claude**, and **LLaMA** using a **single unified prompt**.
"""
)
prompt = st.text_area(
    "Enter your prompt here:",
    height=150,
    placeholder="Explain Python decorators with examples.",
)

if st.button("Compare Models"):
    if not prompt.strip():
        st.warning("Please enter a valid prompt.")
    else:
        with st.spinner("Running models in parallel..."):
            responses = run_parallel(prompt)
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("ChatGPT")
            st.write(responses.get("ChatGPT", ""))

            st.subheader("Gemini")
            st.write(responses.get("Gemini", ""))

            st.subheader("LLaMA")
            st.write(responses.get("LLaMA", ""))
        report_path = generate_report(prompt, responses)
        with open(report_path, "rb") as f:
            st.download_button(
            label="📥 Download Comparison Report (CSV)",
            data=f.read(),
            file_name="comparison_report.csv",
            mime="text/csv",
            )
        st.success("Comparison completed successfully!")