# ================================
# TOPIC: PromptTemplate
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.prompts import PromptTemplate  # PromptTemplate class import karo

# Single variable template — ek variable use karo
template = PromptTemplate(                     # PromptTemplate object banao
    input_variables=["topic"],                 # Variable define karo
    template="Explain {topic} simply."         # Template string jahan {topic} replace hoga
)
print("=== Single Variable Template ===")      # Heading print karo
output = template.format(topic="neural networks")  # Variable ki value do
print(f"Template: {template.template}")        # Template print karo
print(f"Formatted: {output}")                  # Output print karo

# Multi variable template — do variables use karo
multi_template = PromptTemplate(               # Dusra PromptTemplate banao
    input_variables=["topic", "audience"],     # Do variables define karo
    template="Explain {topic} to a {audience} audience."  # Template with two variables
)
print("\n=== Multi Variable Template ===")     # Heading print karo
formatted = multi_template.format(             # Dono variables set karo
    topic="Python",                            # topic variable
    audience="beginner"                        # audience variable
)
print(f"Template: {multi_template.template}")  # Template print karo
print(f"Formatted: {formatted}")               # Output print karo

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/lectures/02_prompt_template.py
# =============================================================
