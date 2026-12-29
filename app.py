
import streamlit as st
from agent.workflow import build_email_agent
from gmail.gmail_service import fetch_emails, fetch_email_by_id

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

# Gmail Inbox Section
st.subheader("📥 Gmail Inbox")

if "emails" not in st.session_state:
    st.session_state.emails = []

if st.button("Load / Refresh Gmail Inbox"):
    try:
        with st.spinner("Fetching emails from Gmail..."):
            st.session_state.emails = fetch_emails(max_results=10)

        st.success("Emails loaded successfully!")

    except Exception as e:
        st.error(f"Unable to fetch emails: {e}")


# Display emails
if st.session_state.emails:

    email_options = [
        f"{email['subject']} — {email['sender']}"
        for email in st.session_state.emails
    ]

    selected_email = st.selectbox(
        "Select an email",
        email_options
    )

    selected_index = email_options.index(selected_email)
    email = st.session_state.emails[selected_index]

    st.write("**Date:**", email["date"])
    st.write("**Preview:**", email["snippet"])

    if st.button("Read Full Email"):
        try:
            with st.spinner("Loading full email..."):
                full_body = fetch_email_by_id(email["id"])

            st.session_state.full_email_id = email["id"]
            st.session_state.full_email_body = full_body

            # Clear previous AI result
            st.session_state.pop("last_result", None)
            st.session_state.pop("last_task", None)
            st.session_state.pop("editable_reply", None)

        except Exception as e:
            st.error(f"Unable to load email: {e}")

    # Show full email only after it has been loaded
    if st.session_state.get("full_email_id") == email["id"]:

        st.subheader("Full Email Content")

        st.text_area(
            "Email Body",
            value=st.session_state.full_email_body,
            height=300,
            disabled=True
        )

        gmail_task = st.selectbox(
            "Choose AI Task for this Email",
            ["Summarize Email", "Classify Email", "Generate Reply"],
            key="gmail_task"
        )

        if st.button("Process This Email with AI"):

            email_data = {
                "sender": email["sender"],
                "subject": email["subject"],
                "body": st.session_state.full_email_body,
                "task": {
                    "Summarize Email": "summarize",
                    "Classify Email": "classify",
                    "Generate Reply": "reply"
                }[gmail_task],
                "result": ""
            }

            try:
                with st.spinner("AI is analyzing your email..."):

                    result = email_agent.invoke(email_data)

                st.session_state.last_result = result["result"]
                st.session_state.last_task = gmail_task
                st.session_state.last_email_id = email["id"]

                if gmail_task == "Generate Reply":
                    st.session_state.editable_reply = result["result"]

                st.success("Email processed successfully!")

            except Exception as e:
                st.error(f"AI processing failed: {e}")

        # Display the latest AI result
        if (
            st.session_state.get("last_email_id") == email["id"]
            and st.session_state.get("last_result")
        ):

            if st.session_state.last_task == "Generate Reply":

                st.subheader("✉️ Edit Your AI-Generated Reply")

                st.text_area(
                    "Review and edit your reply:",
                    height=300,
                    key="editable_reply"
                )
                st.download_button(
                    label="📥 Download Reply",
                    data=st.session_state.editable_reply,
                    file_name="email_reply.txt",
                    mime="text/plain",
                    key="gmail_download"
                )

                st.caption(
                    "Review the reply before copying or sending it."
                )

            else:
                st.subheader("AI Result")
                st.markdown(st.session_state.last_result)


# Manual Email Input Section
st.divider()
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

# Process manually entered email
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

            if task == "Generate Reply":
                st.subheader("✉️ AI-Generated Reply")

                manual_reply = st.text_area(
                    "Review and edit your reply:",
                    value=result["result"],
                    height=300
                )

                st.download_button(
                    label="📥 Download Reply",
                    data=manual_reply,
                    file_name="email_reply.txt",
                    mime="text/plain",
                    key="manual_download"
                )
            else:
                st.subheader("AI Result")
                st.markdown(result["result"])

        except Exception as e:
            st.error(f"Something went wrong: {e}")
