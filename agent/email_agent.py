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
    You are an intelligent email assistant.

    Summarize the following email in simple language.

    Include:
    1. Main purpose of the email.
    2. Important information.
    3. Deadlines or dates, if any.
    4. Any action the recipient needs to take.

    Sender: {sender}
    Subject: {subject}
    Email Body: {body}

    Keep the summary short and clear.
    """

    response = llm.invoke(prompt)

    return response.text
def generate_reply(sender, subject, body, tone="professional"):

    prompt = f"""
    You are a professional email writing assistant.

    Write a suitable reply to the following email.

    Sender: {sender}
    Subject: {subject}
    Email Body: {body}

    Tone: {tone}

    Instructions:
    - Be polite and professional.
    - Keep the reply clear and natural.
    - Do not invent personal information.
    - Do not claim that a CV or file is attached unless explicitly stated.
    - Do not confirm availability unless the recipient's availability is provided.
    - Do not make promises or commitments without evidence.
    - Use placeholders for missing information when necessary.
    - Return only the reply message.
    """

    response = llm.invoke(prompt)

    return response.text