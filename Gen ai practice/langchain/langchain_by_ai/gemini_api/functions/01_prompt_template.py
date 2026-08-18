# ================================
# TOPIC: PromptTemplate - Single & Multi Variables
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.prompts import PromptTemplate  # PromptTemplate class import

print("=== PromptTemplate ===")         # Heading print karo
print()                                # Empty line

# --- Single Variable ---
print("--- Single Variable ---")        # Sub-heading
t1 = PromptTemplate(                     # PromptTemplate banao
    input_variables=["topic"],           # Ek variable define karo
    template="Explain {topic} simply."   # Template string
)

out1 = t1.format(topic="neural networks")  # Variable set karo
print(f"Template: {t1.template}")         # Original template dikhao
print(f"Output: {out1}")                  # Final output dikhao
print()                                   # Empty line

# --- Multiple Variables ---
print("--- Multiple Variables ---")       # Sub-heading
t2 = PromptTemplate(                       # Do variable wala template
    input_variables=["topic", "audience"], # Do variables define karo
    template="Explain {topic} to a {audience} audience."  # Template string
)

out2 = t2.format(topic="Python", audience="beginner")  # Values set karo
print(f"Template: {t2.template}")         # Original template dikhao
print(f"Output: {out2}")                  # Final output dikhao

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/01_prompt_template.py
# =============================================================
