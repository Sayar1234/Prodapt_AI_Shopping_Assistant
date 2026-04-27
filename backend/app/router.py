from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=os.getenv("OPENAI_API_KEY"))

INTENTS = [
    "order_tracking",
    "return_refund",
    "product_recommendation",
    "faq",
    "json_output"
]

def classify_intent(user_message: str) -> str:
    prompt = f"""
Classify the user query into ONE category:

Categories:
- order_tracking
- return_refund
- product_recommendation
- faq
- json_output

Return ONLY the label.

User query: {user_message}
"""

    response = llm.invoke(prompt)
    intent = response.content.strip().lower()

    if intent not in INTENTS:
        return "faq"

    return intent