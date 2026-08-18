# ================================
# TOPIC: AgentType
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.agents import AgentType

print("=== AgentType Enum ===")
print("Available agent strategies:")

agent_types = [
    ("ZERO_SHOT_REACT_DESCRIPTION", "Basic ReAct agent. Sabse common."),
    ("REACT_DOCSTORE", "ReAct with document store. Search+Q&A."),
    ("CONVERSATIONAL_REACT_DESCRIPTION", "Memory ke saath chat."),
    ("STRUCTURED_CHAT_ZERO_SHOT", "Multi-input tools ke liye."),
]

for name, desc in agent_types:
    print(f"  - {name}")
    print(f"    {desc}")
    print()

print("Recommendation: ZERO_SHOT_REACT_DESCRIPTION se start karo")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/13_agent_types.py
# =============================================================
