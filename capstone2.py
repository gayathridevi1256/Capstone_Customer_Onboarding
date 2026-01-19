import pandas as pd
import streamlit as st
from transformers import pipeline
 
# ---------------------------------
# Page Config
# ---------------------------------
st.set_page_config(
    page_title="Local Client Onboarding Assistant",
    layout="wide"
)
 
# ---------------------------------
# App Header
# ---------------------------------
st.title("Local Client Onboarding Assistant")

 
# ---------------------------------
# Load Local Model (Cached)
# ---------------------------------
@st.cache_resource
def load_model():
    return pipeline(
        task="text2text-generation",
        model="google/flan-t5-large"
    )
 
with st.spinner("Loading AI model (first run may take a few minutes)..."):
    generator = load_model()
 
# ---------------------------------
# Helper Functions
# ---------------------------------
 
def summarize_client(profile_text):
    prompt = (
        "Summarize the following client requirement into one clear professional sentence.\n\n"
        f"{profile_text}\n\n"
        "Do not add extra information."
    )
 
    result = generator(
        prompt,
        max_new_tokens=60,
        do_sample=True,
        temperature=0.5,
        top_p=0.9,
        repetition_penalty=1.4,
        no_repeat_ngram_size=2
    )
 
    return result[0]["generated_text"].strip()
 
 
def onboarding_plan(summary):
    prompt = (
        f"Create a clear 3-step onboarding plan for this client requirement:\n"
        f"{summary}\n\n"
        "Use the following format:\n"
        "Step 1: Initial Assessment\n"
        "Step 2: Implementation\n"
        "Step 3: Review and Handover\n\n"
        "Keep steps short and professional."
    )
 
    result = generator(
        prompt,
        max_new_tokens=150,
        do_sample=True,
        temperature=0.6,
        top_p=0.9,
        repetition_penalty=1.4,
        no_repeat_ngram_size=3
    )
 
    text = result[0]["generated_text"]
 
    # Formatting
    for i in range(1, 4):
        text = text.replace(f"Step {i}:", f"\n\n**Step {i}:**")
 
    return text.strip()
 
 
def welcome_email(name, company, summary):
 
    prompt = (
        "You are an enterprise IT service provider writing a client onboarding email.\n\n"
 
        f"Client Name: {name}\n"
        f"Company: {company}\n"
        f"Service Requirement Summary: {summary}\n\n"
 
        "Write a professional business welcome email.\n\n"
 
        "Email must follow these rules:\n"
        "- Formal and corporate tone\n"
        "- Do not repeat the client name inside the body\n"
        "- Do not sound casual or conversational\n"
        "- Do not request personal contact information\n"
        "- Focus on onboarding readiness and next steps\n"
        "- Use clear paragraph structure\n\n"
 
        f"Start with: Dear {name},\n"
        "End with: Best regards,"
    )
 
    result = generator(
        prompt,
        max_new_tokens=220,
        do_sample=False,          # Important for business tone
        repetition_penalty=1.2,
        no_repeat_ngram_size=3
    )
 
    text = result[0]["generated_text"].strip()
 
    # Format enforcement (NOT static content)
    if not text.lower().startswith("dear"):
        text = f"Dear {name},\n\n{text}"
 
    if "best regards" not in text.lower():
        text += "\n\nBest regards,"
 
    return text
 
 
 
 
# ---------------------------------
# UI Logic
# ---------------------------------
 
uploaded_file = st.file_uploader(
    "Upload Client CSV File",
    type=["csv"]
)
 
if uploaded_file:
 
    df = pd.read_csv(uploaded_file)
 
    required_cols = {"name", "company", "services_requested", "notes"}
 
    if not required_cols.issubset(df.columns):
        st.error("CSV must contain columns: name, company, services_requested, notes")
        st.stop()
 
    st.subheader("Client Records")
    st.dataframe(df, use_container_width=True)
 
    client_index = st.selectbox(
        "Select a client",
        options=range(len(df)),
        format_func=lambda i: df.loc[i, "name"]
    )
 
    client = df.loc[client_index]
 
    profile_text = (
        f"Client Name: {client['name']}. "
        f"Company: {client['company']}. "
        f"Services Requested: {client['services_requested']}. "
        f"Additional Notes: {client['notes']}."
    )
 
    if st.button("Generate Onboarding Content"):
 
        with st.spinner("Generating AI content locally..."):
 
            summary = summarize_client(profile_text)
            plan = onboarding_plan(summary)
            email = welcome_email(
                client["name"],
                client["company"],
                summary
            )
 
        col1, col2 = st.columns(2)
 
        with col1:
 
            st.subheader("Client Needs Summary")
            st.success(summary)
 
            st.subheader("3-Step Onboarding Plan")
            st.markdown(plan)
 
        with col2:
 
            st.subheader("Welcome Email Draft")
            st.text_area(
                "Email Content",
                email,
                height=320
            )
 
else:
    st.info("Upload a CSV file to begin")
 
 
 