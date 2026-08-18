# ================================
# TOPIC: LLMChain Concept
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_core.prompts import PromptTemplate  # PromptTemplate import karo

# Prompt template banao
template = PromptTemplate(                      # PromptTemplate object
    input_variables=["topic"],                  # Variable define karo
    template="Explain {topic} in simple words."  # Template string
)
print("=== LLMChain Concept ===")               # Heading
print(f"Template: {template.template}")         # Template print karo

# Manual format karo
topic = "Machine Learning"                      # Topic define karo
formatted = template.format(topic=topic)        # Template format karo
print(f"Formatted Prompt: {formatted}")          # Output print karo

# LLMChain ka concept explain karo
print("\nLLMChain combines prompt + LLM:")       # Concept explain
print("  chain = LLMChain(llm=llm, prompt=template)")  # Code structure
print("  result = chain.run(topic='ML')")        # Usage example
print("\nNOTE: LLMChain is the classic approach. LCEL ab recommended hai.")  # Note

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/04_llm_chain.py
# =============================================================
