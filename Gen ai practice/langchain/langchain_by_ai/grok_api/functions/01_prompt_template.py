# ================================
# TOPIC: PromptTemplate
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain.prompts import PromptTemplate

# Single variable template
template = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} simply."
)
print("=== PromptTemplate ===")
print(f"Template: {template.template}")
formatted = template.format(topic="neural networks")
print(f"Formatted: {formatted}")

# Multiple variables template
multi = PromptTemplate(
    input_variables=["topic", "audience"],
    template="Explain {topic} to a {audience} audience."
)
formatted_multi = multi.format(topic="Python", audience="beginner")
print(f"Multi: {formatted_multi}")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/01_prompt_template.py
# =============================================================
