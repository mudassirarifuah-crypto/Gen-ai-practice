# ================================
# TOPIC: Chains & LCEL
# API: NVIDIA | Model: meta/llama3-70b-instruct
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_nvidia_ai_endpoints import ChatNVIDIA  # NVIDIA API ka client
llm = ChatNVIDIA(model="meta/llama3-70b-instruct", api_key=os.getenv("NVIDIA_API_KEY"))  # LLM object

from langchain_core.prompts import ChatPromptTemplate  # Prompt template import
from langchain_core.output_parsers import StrOutputParser  # Output parser import

print("=== LCEL Chain Concept ===")                # Heading
print("LCEL ka matlab LangChain Expression Language")  # LCEL explain
print("Pipe operator (|) se components jodte hain")  # Pipe operator explain

# Prompt template banao
prompt = ChatPromptTemplate.from_template(         # ChatPromptTemplate banao
    "Explain {topic} in one sentence."             # Template string
)
print(f"\nPrompt template ready")                  # Confirmation

# Output parser banao
parser = StrOutputParser()                         # String output parser banao
print(f"StrOutputParser ready")                    # Parser confirmation

# LCEL chain structure batayein
print("\nChain Structure:")                        # Chain structure heading
print("  prompt | llm | parser")                   # LCEL chain dikhao
print("  Yani: input -> prompt -> llm -> parser -> output")  # Flow explain

print("\nLCEL modern approach hai — streaming aur debugging support karta hai")  # Benefit

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run nvidia_api/lectures/04_chains_lcel.py
# =============================================================
