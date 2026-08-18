# ================================
# TOPIC: PromptTemplate — Single & Multi Variable
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.prompts import PromptTemplate  # PromptTemplate import karo

# Single variable template
template = PromptTemplate(                     # PromptTemplate object banao
    input_variables=["topic"],                 # Ek variable define karo
    template="Explain {topic} simply."         # Template string
)
print("=== Single Variable Template ===")      # Heading
out = template.format(topic="neural networks") # Variable set karo
print(f"Template: {template.template}")        # Template print karo
print(f"Formatted: {out}")                     # Output print karo

# Multi variable template
multi = PromptTemplate(                        # Dusra template — do variables
    input_variables=["topic", "audience"],     # Do variables
    template="Explain {topic} to a {audience} audience."  # Template with two vars
)
print("\n=== Multi Variable Template ===")     # Heading
out2 = multi.format(topic="Python", audience="beginner")  # Values set karo
print(f"Template: {multi.template}")           # Template print karo
print(f"Formatted: {out2}")                    # Output print karo

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/functions/01_prompt_template.py
# =============================================================
