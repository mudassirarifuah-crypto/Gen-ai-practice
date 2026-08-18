# ================================
# TOPIC: LCEL Chain Components
# API: Gemini | Model: gemini-pro
# Level: Beginner
# ================================

import os                              # OS module
from dotenv import load_dotenv         # .env file load karne ke liye
load_dotenv()                          # .env file activate karo

from langchain_google_genai import ChatGoogleGenerativeAI  # Google Gemini ka client
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GEMINI_API_KEY"))  # LLM object

from langchain.prompts import ChatPromptTemplate  # ChatPromptTemplate import
from langchain_core.output_parsers import StrOutputParser  # Parser import

print("=== LCEL Chain Components ===") # Heading print karo
print("LCEL chain 3 components se banti hai: prompt | llm | parser")  # Hindi explain
print()                                # Empty line

# Component 1: Prompt
print("--- Component 1: Prompt ---")   # Prompt section
prompt = ChatPromptTemplate.from_template(  # Prompt template banao
    "Summarize this in one sentence: {text}"  # Template
)
print(f"  Prompt template ready: {prompt}")  # Print prompt
print(f"  Variables: {prompt.input_variables}")  # Print variables
print()                                # Empty line

# Component 2: LLM
print("--- Component 2: LLM ---")      # LLM section
print(f"  LLM: Google Gemini Pro")     # LLM info
print(f"  Model: gemini-pro")          # Model name
print()                                # Empty line

# Component 3: Parser
print("--- Component 3: Parser ---")   # Parser section
parser = StrOutputParser()              # Parser banao
print(f"  Parser type: {type(parser).__name__}")  # Print type
print(f"  Parser ready: {parser}")     # Confirm
print()                                # Empty line

print("=== Complete Chain ===")        # Chain summary
print("  chain = prompt | llm | parser")  # LCEL structure
print("  result = chain.invoke({'text': 'LangChain is a framework...'})")  # Usage
print()                                # Empty line

print("Sample Input:")                 # Sample heading
sample = "LangChain is a framework for building LLM applications"  # Sample
print(f"  '{sample}'")                 # Print sample
print()                                # Empty line

print("Flow: prompt format karega -> LLM process karega -> parser string nikaalega")  # Flow

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run gemini_api/exercises/exercise_03.py
# =============================================================
