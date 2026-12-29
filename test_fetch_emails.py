
from gmail.gmail_service import get_gmail_service

def fetch_recent_emails(max_results=5):

    service = get_gmail_service()

    # Get recent email IDs
    results = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])

    print(f"\nFound {len(messages)} emails\n")

    for message in messages:

        # Get complete email details
        email = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()

        headers = email["payload"].get("headers", [])

        sender = "Unknown"
        subject = "No Subject"

        for header in headers:
            if header["name"].lower() == "from":
                sender = header["value"]

            if header["name"].lower() == "subject":
                subject = header["value"]

        print("--------------------------------")
        print("From:", sender)
        print("Subject:", subject)
        print("Preview:", email.get("snippet", ""))
        print("--------------------------------")


fetch_recent_emails()
