from gmail.gmail_service import get_gmail_service
from utils.email_parser import extract_email_body
from agent.email_agent import summarize_email

service = get_gmail_service()

print("Fetching latest email...")

results = service.users().messages().list(
    userId="me",
    maxResults=1
).execute()

messages = results.get("messages", [])

if messages:
    email = service.users().messages().get(
        userId="me",
        id=messages[0]["id"],
        format="full"
    ).execute()

    headers = email["payload"].get("headers", [])

    sender = next(
        (h["value"] for h in headers if h["name"].lower() == "from"),
        "Unknown"
    )

    subject = next(
        (h["value"] for h in headers if h["name"].lower() == "subject"),
        "No Subject"
    )

    body = extract_email_body(email["payload"])

    print("\nGenerating AI summary...")

    summary = summarize_email(sender, subject, body)

    print("\n========== EMAIL SUMMARY ==========")
    print(summary)

else:
    print("No emails found.")