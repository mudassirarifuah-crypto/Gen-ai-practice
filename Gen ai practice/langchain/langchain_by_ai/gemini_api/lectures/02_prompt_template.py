# ================================
# TOPIC: PromptTemplate
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.prompts import PromptTemplate  # PromptTemplate class import karo

# --- Single Variable Example ---
print("=== Single Variable PromptTemplate ===")  # Heading print karo

template_1 = PromptTemplate(             # PromptTemplate object banao
    input_variables=["topic"],           # Variable define karo
    template="Explain {topic} simply."   # Template string jahan {topic} replace hoga
)

output_1 = template_1.format(topic="neural networks")  # topic variable ki value set karo
print(f"Template: {template_1.template}")   # Original template print karo
print(f"Formatted: {output_1}")             # Final output print karo
print()                                     # Empty line

# --- Multiple Variables Example ---
print("=== Multiple Variables PromptTemplate ===")  # Heading print karo

template_2 = PromptTemplate(             # Do variable wala template banao
    input_variables=["topic", "audience"],  # Do variables define karo
    template="Explain {topic} to a {audience} audience."  # Template with 2 variables
)

output_2 = template_2.format(topic="Python", audience="beginner")  # Dono variables set karo
print(f"Template: {template_2.template}")   # Original template print karo
print(f"Formatted: {output_2}")             # Final output print karo
print()                                     # Empty line

print("PromptTemplate se hum dynamic prompts bana sakte hain")  # Hindi explanation
print("Jahan bhi {variable} hai, wahan value replace ho jati hai")  # Concept explain

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/lectures/02_prompt_template.py
# =============================================================
