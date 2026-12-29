from agent.email_agent import generate_reply

sender = "hr@company.com"
subject = "Python Developer Internship Opportunity"

body = """
Dear Applicant,

We are offering a Python Developer Internship.
Interested candidates are requested to share their CV
and confirm their availability for an interview.

Regards,
HR Team
"""

reply = generate_reply(sender, subject, body)

print("\n========== AI GENERATED REPLY ==========")
print(reply)