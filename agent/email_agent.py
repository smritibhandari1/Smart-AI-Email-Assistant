from config import GEMINI_API_KEY
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GEMINI_API_KEY
)

def classify_email(sender, subject, body):

    prompt = f"""
    You are an intelligent email classification assistant.

    Analyze this email and classify it into one category:

    Job Opportunity
    Internship
    Personal
    Promotional
    Important
    Other

    Also identify its priority as:
    High, Medium, or Low.

    Sender: {sender}
    Subject: {subject}
    Email Body: {body}

    Return:
    Category:
    Priority:
    Reason:
    """

    response = llm.invoke(prompt)

    return response.text

def summarize_email(sender, subject, body):

    prompt = f"""
    You are an accurate email summarization assistant.

    Your task is to summarize ONLY the information
    explicitly present in the provided email.

    STRICT RULES:
    1. Never invent names, job positions, qualifications,
    experience, attachments, or events.
    2. Never assume that a CV or file is attached.
    3. Do not use information from previous emails or conversations.
    4. Do not make guesses or add outside information.
    5. If information is missing, write "Not mentioned in the email."
    6. Base every statement strictly on the email content.

    Summarize using these headings:

    1. Main Purpose:
    2. Important Information:
    3. Deadlines or Dates:
    4. Action Required:

    Sender: {sender}
    Subject: {subject}

    Email Content:
    {body}

    Remember: Accuracy is more important than providing
    a detailed summary.
    """

    response = llm.invoke(prompt)
    return response.text

def generate_reply(sender, subject, body, tone="professional"):

    prompt = f"""
You are a professional email writing assistant.

Your task is to write an appropriate reply to the email below.

Sender: {sender}
Subject: {subject}

Email Content:
{body}

Instructions:
1. Write a natural and polite email reply.
2. Use a professional tone.
3. Acknowledge the sender's message.
4. Respond appropriately to the email content.
5. Do not summarize the original email.
6. Do not invent personal information or qualifications.
7. Do not make promises or commitments without evidence.
8. Never promise to provide products, samples, services,
   discounts, or documents unless the original email confirms
   that they are available.

9. Never invent prices, shipping costs, delivery dates,
   or business policies.

10. If information is missing, politely say that it needs
    to be confirmed before making a commitment.
11. Do not claim that any attachment is included unless appropriate.
12. Keep the reply concise and meaningful.
13. Return only the reply message.

Tone: {tone}
"""

    response = llm.invoke(prompt)

    return response.text


    response = llm.invoke(prompt)

    return response.text