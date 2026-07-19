import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()
if "summary" not in st.session_state:
    st.session_state.summary = ""

if "diet" not in st.session_state:
    st.session_state.diet = ""

if "blood_report" not in st.session_state:
    st.session_state.blood_report = ""

if "messages" not in st.session_state:
    st.session_state.messages = []
# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(
    page_title="🩸 Blood Report Analyzer",
    page_icon="🩸",
    layout="wide"
)

st.title("🩸 AI Blood Report Analyzer")
st.write("Upload or paste your blood report to receive an AI-generated summary and personalized diet plan.")

input_method = st.radio(
    "Choose Input Method",
    ["Upload Blood Report (.txt)", "Paste Blood Report"]
)

blood_report = ""

# -----------------------------
# Upload TXT
# -----------------------------
if input_method == "Upload Blood Report (.txt)":

    uploaded_file = st.file_uploader(
        "Upload Blood Report",
        type=["txt"]
    )

    if uploaded_file is not None:
        blood_report = uploaded_file.read().decode("utf-8")

# -----------------------------
# Paste Report
# -----------------------------
else:

    blood_report = st.text_area(
        "Paste Blood Report",
        height=350
    )

# -----------------------------
# Analyze Button
# -----------------------------
if st.button("🔍 Analyze Report"):

    if blood_report.strip() == "":
        st.warning("Please upload or paste a blood report.")
        st.stop()

    # -----------------------------
    # Summary Prompt
    # -----------------------------
    summary_prompt = f"""
You are an expert medical assistant.

Analyze the following blood report and provide:

1. Overall Summary
2. Abnormal Findings
3. Normal Findings
4. Recommendations

Write in simple patient-friendly language.

Blood Report:

{blood_report}
"""

    # -----------------------------
    # Diet Prompt
    # -----------------------------
    diet_prompt = f"""
You are an experienced nutritionist.

Based on the following blood report, recommend a healthy personalized diet.

Include:

- Foods to Eat
- Foods to Avoid
- Hydration Tips
- Lifestyle Recommendations

Keep the advice practical and easy to follow.
Do not diagnose diseases or prescribe medication.

Blood Report:

{blood_report}
"""

    with st.spinner("Analyzing Blood Report..."):

        summary_response = client.responses.create(
            model="gpt-4o-mini",
            input=summary_prompt
        )

        diet_response = client.responses.create(
            model="gpt-4o-mini",
            input=diet_prompt
        )

        summary = summary_response.output_text
        diet = diet_response.output_text
        st.session_state.summary = summary
        st.session_state.diet = diet
        st.session_state.blood_report = blood_report

if st.session_state.summary and st.session_state.diet:

    st.success("Analysis Complete!")


    tab1, tab2, tab3 = st.tabs(["📋 Blood Report Summary", "🥗 Diet Plan", "ask Questions"])

    with tab1:
        st.markdown(st.session_state.summary)

    with tab2:
        st.markdown(st.session_state.diet)

    with tab3:
        st.markdown("You can ask questions about your blood report and diet plan here.")
        st.divider()
        st.header("💬 Ask Questions About Your Report")
        
        question = st.chat_input("Ask anything about your blood report")

        if question:

            prompt = f"""
    You are a helpful medical assistant.

    Use ONLY the following information to answer the user's question.

    Blood Report Summary:
    {st.session_state.summary}

    Diet Plan:
    {st.session_state.diet}

    Question:
    {question}
    """

            response = client.responses.create(
                model="gpt-4o-mini",
                input=prompt
            )

            st.markdown("### 🤖 Answer")
            st.write(response.output_text)

with st.expander("📄 Uploaded Blood Report"):
    st.text(st.session_state.blood_report)
