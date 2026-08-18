# ================================
# TOPIC: initialize_agent - Agent Factory Function
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.agents import initialize_agent, Tool, AgentType  # Agent imports

# Tool function banate hain
def count_words(text: str) -> str:       # Simple word count tool
    return f"Word count: {len(text.split())}"  # Count words

# Tool object banao
tools = [                                # Tools ki list
    Tool(                                # Ek tool
        name="WordCounter",              # Tool name
        func=count_words,                # Tool function
        description="Counts words in a text string"  # Description
    )
]

print("=== initialize_agent ===")       # Heading print karo
print("initialize_agent ek factory function hai")  # Hindi explain
print("Jo tools + LLM le kar agent banata hai")  # Purpose
print()                                # Empty line

print("Code Pattern:")                  # Code pattern
print('  agent = initialize_agent(')    # Function call
print('      tools=tools,')              # Tools parameter
print('      llm=llm,')                  # LLM parameter
print('      agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,')  # Agent type
print('      verbose=True')              # Debug output
print('  )')
print()                                # Empty line

print("Agent Runtime Behavior:")        # Behavior heading
print("  1. User query aati hai")        # Step 1
print("  2. Agent decide karta hai kaunsa tool use karna hai")  # Step 2
print("  3. Tool execute hota hai")    # Step 3
print("  4. Observation milta hai")     # Step 4
print("  5. Final answer generate hota hai")  # Step 5
print()                                # Empty line

print("Agent apne aap decide karta hai ki kaunsa tool use karna hai")  # Hindi summary

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/functions/11_initialize_agent.py
# =============================================================
