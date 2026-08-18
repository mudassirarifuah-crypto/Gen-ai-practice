# ================================
# TOPIC: RetrievalQA
# API: Groq | Model: llama3-8b-8192
# Level: Beginner
# ================================

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(model="llama3-8b-8192", api_key=os.getenv("GROQ_API_KEY"))

from langchain.chains import RetrievalQA

print("=== RetrievalQA ===")
print("Components:")
print("  1. LLM — answer generate karega")
print("  2. Retriever — relevant chunks dhundhega")
print("  3. Chain type — processing strategy")
print()
print("Chain types:")
print("  stuff       -> saare documents ek saath LLM ko bheje")
print("  map_reduce  -> har document alag process, phir combine")
print("  refine      -> iterate karte jaaye")
print()
print("Usage:")
print("  qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)")
print("  qa.run('What does FAISS do?')")

# =============================================================
# HOW TO RUN
# =============================================================
# cd langchain_by_ai
# uv pip install -r requirements.txt
# uv run grok_api/functions/16_retrieval_qa.py
# =============================================================
