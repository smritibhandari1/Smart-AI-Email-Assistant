from config import GEMINI_API_KEY
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GEMINI_API_KEY
)

print("Connecting to Gemini...")

response = llm.invoke("Introduce yourself briefly.")

print("\nGemini Response:\n")
print(response.text)