# ================================
# TOPIC: Chains & LCEL
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.prompts import PromptTemplate  # PromptTemplate import karo
from langchain_core.output_parsers import StrOutputParser  # Output parser import karo

print("=== LCEL (LangChain Expression Language) ===")  # Heading print karo
print()                                # Empty line

# Prompt template banao
prompt = PromptTemplate(                # Simple prompt template
    input_variables=["topic"],          # Variable define karo
    template="Explain {topic} in one sentence."  # Template string
)

print("Chain Components:")             # Components ka heading print karo
print("1. Prompt = PromptTemplate")     # Component 1 - prompt
print("   prompt.format(topic='RAG')")  # Example usage
print()                                # Empty line

print("2. LLM = ChatGoogleGenerativeAI")  # Component 2 - LLM
print("   llm.invoke(prompt)")          # Example usage
print()                                # Empty line

print("3. Parser = StrOutputParser")    # Component 3 - parser
parser = StrOutputParser()              # Parser object banao
print("   parser.invoke(llm_output) -> string")  # Example usage
print()                                # Empty line

print("LCEL Pipe Operator (|):")        # LCEL ka concept explain
print("chain = prompt | llm | parser")  # Chain structure
print("result = chain.invoke({'topic': 'AI'})")  # Chain invoke karo
print()                                # Empty line

print("LCEL Benefits:")                # LCEL ke benefits
print("- Simple syntax using pipe (|) operator")  # Benefit 1
print("- Streaming support")            # Benefit 2
print("- Easy to compose multiple chains")  # Benefit 3
print("- Type-safe output parsing")    # Benefit 4

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/lectures/04_chains_lcel.py
# =============================================================
