
import streamlit as st
from agent.workflow import build_email_agent

# Page configuration
st.set_page_config(
    page_title="Smart AI Email Assistant",
    page_icon="📧",
    layout="wide"
)

# Initialize LangGraph agent
email_agent = build_email_agent()

# Application title
st.title("📧 Smart AI Email Assistant")

st.write(
    "Your intelligent assistant for managing emails "
    "with Artificial Intelligence."
)

st.divider()

# Email input section
st.subheader("Enter Email Details")

sender = st.text_input("Sender Email")

subject = st.text_input("Email Subject")

body = st.text_area(
    "Email Content",
    height=200,
    placeholder="Paste your email content here..."
)

# Select AI task
st.subheader("Choose an AI Task")

task = st.selectbox(
    "What would you like the assistant to do?",
    ["Classify Email", "Summarize Email", "Generate Reply"]
)

# Process email
if st.button("Process Email", type="primary"):

    if not sender or not subject or not body:
        st.warning("Please fill in all email details.")

    else:
        task_mapping = {
            "Classify Email": "classify",
            "Summarize Email": "summarize",
            "Generate Reply": "reply"
        }

        email_data = {
            "sender": sender,
            "subject": subject,
            "body": body,
            "task": task_mapping[task],
            "result": ""
        }

        try:
            with st.spinner("AI is processing your email..."):

                result = email_agent.invoke(email_data)

            st.success("Email processed successfully!")

            st.subheader("AI Result")
            st.markdown(result["result"])

        except Exception as e:
            st.error(f"Something went wrong: {e}")
