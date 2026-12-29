
from gmail.gmail_service import get_gmail_service

print("Connecting to Gmail...")

service = get_gmail_service()

# Get Gmail account information
profile = service.users().getProfile(
    userId="me"
).execute()

print("\nGmail connected successfully!")
print("Email address:", profile["emailAddress"])
print("Total messages:", profile["messagesTotal"])
print("Total threads:", profile["threadsTotal"])
