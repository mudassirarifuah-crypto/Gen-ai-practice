# ================================
# TOPIC: Exercise — PromptTemplate vs ChatPromptTemplate
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_core.prompts import PromptTemplate  # PromptTemplate import
from langchain_core.prompts import ChatPromptTemplate  # ChatPromptTemplate import

# PromptTemplate — simple string template
pt = PromptTemplate(                              # PromptTemplate banao
    input_variables=["topic"],                    # Ek variable
    template="Explain {topic} in simple terms."   # Template string
)
print("=== PromptTemplate ===")                   # Heading
out1 = pt.format(topic="Machine Learning")        # Format karo
print(f"Output: {out1}")                          # Print output

# ChatPromptTemplate — system + human messages
cpt = ChatPromptTemplate.from_messages([          # ChatPromptTemplate banao
    ("system", "You are an expert teacher."),     # System role
    ("human", "Teach me about {topic}")           # Human message
])
print("\n=== ChatPromptTemplate ===")             # Heading
msgs = cpt.format_messages(topic="Python")        # Messages format karo
for m in msgs:                                    # Har message print karo
    print(f"  {m.type}: {m.content}")             # Type + content

# Key difference
print("\nKey Difference:")                        # Difference heading
print("PromptTemplate -> simple text prompts ke liye")  # PT use case
print("ChatPromptTemplate -> multi-role messages ke liye (system/human/ai)")  # CPT use case

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/exercises/exercise_01.py
# =============================================================
