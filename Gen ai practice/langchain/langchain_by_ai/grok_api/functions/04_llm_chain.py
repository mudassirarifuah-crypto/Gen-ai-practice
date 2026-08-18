# ================================
# TOPIC: LLMChain
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.prompts import PromptTemplate

# Prompt banao
template = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in simple words."
)
print("=== LLMChain ===")
print(f"Template: {template.template}")
formatted = template.format(topic="Machine Learning")
print(f"Formatted: {formatted}")
print()
print("LLMChain combines prompt + LLM:")
print("  chain = LLMChain(llm=llm, prompt=template)")
print("  result = chain.run(topic='ML')")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/04_llm_chain.py
# =============================================================
