# ================================
# TOPIC: SimpleSequentialChain
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_core.prompts import PromptTemplate  # PromptTemplate import karo

print("=== SimpleSequentialChain ===")           # Heading
print("Do chains hain — ek ke baad ek chalti hain")  # Hindi explain

# Chain 1: Summarization
summarize = PromptTemplate(                      # First prompt
    input_variables=["text"],                    # Input variable
    template="Summarize this: {text}"            # Summarize instruction
)
print(f"\nChain 1 (Summarize): {summarize.template}")  # Template print

# Chain 2: Translation
translate = PromptTemplate(                      # Second prompt
    input_variables=["text"],                    # Input variable
    template="Translate to Hindi: {text}"        # Translate instruction
)
print(f"Chain 2 (Translate): {translate.template}")  # Template print

# Flow demonstration
sample = "LangChain is an amazing framework"     # Sample input
print(f"\nInput: {sample}")                      # Input print karo
print("Flow: Input -> Chain1 (summarize) -> Chain2 (translate)")  # Flow explain
s1 = summarize.format(text=sample)               # Chain1 prompt format
print(f"Chain1 output prompt: {s1}")             # Chain1 output
s2 = translate.format(text="[chain1 ka output]") # Chain2 prompt format
print(f"Chain2 output prompt: {s2}")             # Chain2 output

print("\nSimpleSequentialChain mein ek input -> ek output flow hota hai")  # Summary

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/05_simple_sequential_chain.py
# =============================================================
