from agent.email_agent import classify_email

sender = "hr@company.com"
subject = "Python Developer Internship Opportunity"

body = """
We are looking for Python developer interns.
Students with basic Python knowledge can apply.
Please send your CV to our HR department.
"""

result = classify_email(sender, subject, body)

print("\nAI Email Classification:\n")
print(result)