# import os
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# # Load environment variables
# load_dotenv()

# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# if not GOOGLE_API_KEY:
#     raise ValueError("❌ GOOGLE_API_KEY not found in .env file")

# # Initialize Gemini LLM
# llm = ChatGoogleGenerativeAI(
#     model="gemini-3-flash-preview",
#     google_api_key=GOOGLE_API_KEY,
#     temperature=0.5,
# )

# def generate_email_reply(prompt: str) -> str:
#     response = llm.invoke(prompt)

#     # Gemini returns structured output → extract plain text
#     if isinstance(response, list):
#         return response[0]["text"]

#     return response.content

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage

# Load env
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("❌ GOOGLE_API_KEY not found")

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.5,
)

def generate_email_reply(prompt: str) -> str:
    response = llm.invoke(prompt)

    # ✅ CASE 1: AIMessage (Gemini default)
    if isinstance(response, AIMessage):
        content = response.content

        # Gemini returns list of dicts
        if isinstance(content, list):
            return content[0].get("text", "")

        # Fallback
        return str(content)

    # ✅ CASE 2: Anything else
    return str(response)