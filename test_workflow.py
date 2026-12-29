from agent.workflow import build_email_agent

email_agent = build_email_agent()

email_data = {
    "sender": "hr@company.com",
    "subject": "Python Developer Internship",
    "body": """
    We are offering a Python Developer Internship.
    Interested students can apply by sending their CV.
    """,
    "task": "reply",
    "result": ""
}

print("Running Smart AI Email Agent...")

result = email_agent.invoke(email_data)

print("\n========== AGENT RESULT ==========")
print(result["result"])