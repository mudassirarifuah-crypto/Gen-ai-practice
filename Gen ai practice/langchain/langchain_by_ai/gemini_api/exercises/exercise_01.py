# ================================
# TOPIC: PromptTemplate vs ChatPromptTemplate
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain.prompts import PromptTemplate  # PromptTemplate import
from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import

print("=== PromptTemplate vs ChatPromptTemplate ===")  # Heading
print("Dono templates ka comparison")   # Hindi heading
print()                                # Empty line

# --- PromptTemplate Example ---
print("--- PromptTemplate ---")         # Section heading
pt = PromptTemplate(                     # Basic prompt template
    input_variables=["topic"],           # Input variable
    template="Explain {topic} in simple terms."  # Template
)

pt_output = pt.format(topic="Machine Learning")  # Format karo
print(f"  Template: {pt.template}")      # Original template
print(f"  Output: {pt_output}")          # Formatted output
print()                                 # Empty line

# --- ChatPromptTemplate Example ---
print("--- ChatPromptTemplate ---")     # Section heading
cpt = ChatPromptTemplate.from_messages([  # Chat prompt banao
    ("system", "You are an expert teacher."),  # System role
    ("human", "Teach me about {topic}")  # Human message
])

cpt_messages = cpt.format_messages(topic="Python")  # Messages format karo
print("  Generated Messages:")           # Messages heading
for msg in cpt_messages:                # Har message print
    print(f"    [{msg.type}] {msg.content}")  # Role + content
print()                                 # Empty line

# --- Key Differences ---
print("--- Key Differences ---")        # Differences heading
print("  PromptTemplate:")              # PT explain
print("    - Single string template")    # PT feature
print("    - Simple key-value formatting")  # PT feature
print("    - Use: basic text generation")  # PT use case
print()                                 # Empty line
print("  ChatPromptTemplate:")          # CPT explain
print("    - Multiple message roles (system/human/ai)")  # CPT feature
print("    - Better for chat applications")  # CPT feature
print("    - Use: conversational AI")    # CPT use case

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/exercises/exercise_01.py
# =============================================================
