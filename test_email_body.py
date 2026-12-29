
from gmail.gmail_service import get_gmail_service
from utils.email_parser import extract_email_body

service = get_gmail_service()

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

    body = extract_email_body(email["payload"])

    print("\nFULL EMAIL BODY:\n")
    print(body)

else:
    print("No emails found.")
