from langchain_core.prompts import  PromptTemplate

email_reply_prompt = PromptTemplate(
    input_variables=["email"],
    template="""
You are a professional assistant.

Write a polite, clear, and professional email reply for the following email.
Keep the tone friendly and concise.

Email:
{email}

Reply:
"""
)