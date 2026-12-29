from gmail.gmail_service import get_gmail_service
from utils.email_parser import extract_email_body
from agent.email_agent import classify_email

service = get_gmail_service()

print("Fetching your latest 5 emails...")

results = service.users().messages().list(
    userId="me",
    maxResults=5
).execute()

messages = results.get("messages", [])

if messages:
    for index, message in enumerate(messages, start=1):

        email = service.users().messages().get(
            userId="me",
            id=message["id"],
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

        print(f"\n========== EMAIL {index} ==========")
        print("Sender:", sender)
        print("Subject:", subject)

        print("\nAnalyzing with Gemini...")

        result = classify_email(sender, subject, body)

        print("\nAI CLASSIFICATION:")
        print(result)

        print("\n" + "=" * 45)

else:
    print("No emails found.")