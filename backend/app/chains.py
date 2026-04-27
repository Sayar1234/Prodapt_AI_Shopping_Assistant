from langchain_openai import ChatOpenAI
from app.prompts import (
    order_prompt,
    return_prompt,
    product_prompt,
    faq_prompt,
    json_prompt
)
from app.memory import memory_store

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)


def run_chain(intent: str, user_message: str, user_id: str):

    memory = memory_store.get(user_id)

    if intent == "order_tracking":
        prompt = order_prompt
    elif intent == "return_refund":
        prompt = return_prompt
    elif intent == "product_recommendation":
        prompt = product_prompt
    elif intent == "json_output":
        prompt = json_prompt
    else:
        prompt = faq_prompt

    chain = prompt | llm

    result = chain.invoke({
        "input": user_message,
        "memory": memory
    })

    memory_store.add(user_id, user_message)

    return result.content