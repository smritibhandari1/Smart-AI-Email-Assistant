from gmail.gmail_service import fetch_emails

print("Fetching emails from Gmail...")

emails = fetch_emails(max_results=10)

for index, email in enumerate(emails, start=1):

    print(f"\n========== EMAIL {index} ==========")
    print("Sender:", email["sender"])
    print("Subject:", email["subject"])
    print("Date:", email["date"])
    print("Preview:", email["snippet"])