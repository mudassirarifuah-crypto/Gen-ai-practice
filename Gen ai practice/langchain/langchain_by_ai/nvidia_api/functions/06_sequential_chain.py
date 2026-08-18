# ================================
# TOPIC: SequentialChain (Named Variables)
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_core.prompts import PromptTemplate  # PromptTemplate import karo

print("=== SequentialChain (Advanced) ===")        # Heading
print("SimpleSequentialChain vs SequentialChain:")  # Comparison heading
print("  Simple: ek input -> ek output (single variable)")  # Simple explain
print("  Sequential: multiple named variables map kar sakte hain")  # Advanced explain

# Chain 1 — input_text se summary banaye
c1_prompt = PromptTemplate(                        # Chain 1 prompt
    input_variables=["input_text"],                # Input variable ka naam
    template="Summarize: {input_text}"             # Summarize instruction
)

# Chain 2 — summary ko translate kare
c2_prompt = PromptTemplate(                        # Chain 2 prompt
    input_variables=["summary"],                   # Input variable — chain1 ka output
    template="Translate this summary: {summary}"   # Translate instruction
)

print(f"\nChain 1 input:  input_text")             # Chain 1 ka input
print(f"Chain 1 output: summary")                  # Chain 1 ka output (key)
print(f"Chain 2 input:  summary (from chain 1)")   # Chain 2 ka input (mapped)
print(f"Chain 2 output: translated_summary")        # Chain 2 ka output

print("\nSequentialChain mein output_key aur input_variables map karte hain")  # Explain
print("Yeh complex pipelines ke liye useful hai")   # Use case

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/06_sequential_chain.py
# =============================================================
