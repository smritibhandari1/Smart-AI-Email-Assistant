
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Permission to read Gmail messages
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def get_gmail_service():
    creds = None

    # Check whether we already have a saved login token
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json", SCOPES
        )

    # Refresh or request authorization if necessary
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save login token for future use
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    # Connect to Gmail API
    service = build("gmail", "v1", credentials=creds)

    return service

def fetch_emails(max_results=10):

    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])

    email_list = []

    for message in messages:

        email = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=["From", "Subject", "Date"]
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

        date = next(
            (h["value"] for h in headers if h["name"].lower() == "date"),
            "Unknown"
        )

        email_list.append({
            "id": message["id"],
            "sender": sender,
            "subject": subject,
            "date": date,
            "snippet": email.get("snippet", "")
        })

    return email_list

from utils.email_parser import extract_email_body


def fetch_email_by_id(email_id):

    service = get_gmail_service()

    email = service.users().messages().get(
        userId="me",
        id=email_id,
        format="full"
    ).execute()

    body = extract_email_body(email["payload"])

    return body