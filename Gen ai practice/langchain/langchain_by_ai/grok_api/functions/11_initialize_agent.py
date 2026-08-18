# ================================
# TOPIC: initialize_agent
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.agents import initialize_agent, Tool, AgentType

def get_word_count(text: str) -> str:
    return f"Word count: {len(text.split())}"

tools = [Tool(name="WordCounter", func=get_word_count, description="Counts words in text.")]

print("=== initialize_agent ===")
print("Agent factory function")
print(f"Tools: {len(tools)}")
print()
print("Available agent types:")
print("  1. ZERO_SHOT_REACT_DESCRIPTION (sabse common)")
print("  2. CHAT_CONVERSATIONAL_REACT_DESCRIPTION")
print("  3. STRUCTURED_CHAT_ZERO_SHOT")
print()
print("Usage: initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/11_initialize_agent.py
# =============================================================
