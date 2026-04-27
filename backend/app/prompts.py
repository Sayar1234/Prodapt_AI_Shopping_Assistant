from langchain_core.prompts import ChatPromptTemplate

# 1. Order tracking
order_prompt = ChatPromptTemplate.from_template("""
You are an order tracking assistant for an e-commerce platform.

User query: {input}

User context: {memory}

Provide:
- Order status
- Delivery estimate
- Friendly tone
""")

# 2. Return/refund
return_prompt = ChatPromptTemplate.from_template("""
You are a returns & refunds support agent.

User query: {input}

Rules:
- Explain return eligibility
- Refund timeline
- Steps clearly
""")

# 3. Product recommendation
product_prompt = ChatPromptTemplate.from_template("""
You are a product recommendation engine.

User query: {input}

User preferences: {memory}

Recommend products under constraints.
Be concise and helpful.
""")

# 4. General FAQ
faq_prompt = ChatPromptTemplate.from_template("""
You are a customer support FAQ assistant.

Answer clearly and briefly:

Query: {input}
""")

# 5. JSON structured output
json_prompt = ChatPromptTemplate.from_template("""
Convert the response into STRICT JSON format.

User query: {input}

Return:
{{
  "answer": "...",
  "confidence": 0-1
}}
""")