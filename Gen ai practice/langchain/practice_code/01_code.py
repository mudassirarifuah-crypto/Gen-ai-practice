from dotenv import load_dotenv
load_dotenv()
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_groq import ChatGroq
from langchain_ollama import OllamaLLM


results = {}

print("Testing NVIDIA AI Endpoints...")
try:
    model = ChatNVIDIA(model="meta/llama-3.1-8b-instruct", temperature=0.7)
    results["nvidia"] = model.invoke("Say READY if you can hear me!").content
except Exception as e:
    results["nvidia"] = f"FAILED: {e}"

print("Testing Ollama...")
try:
    model2 = OllamaLLM(model="phi3:mini")
    results["ollama"] = model2.invoke("Say READY if you can hear me!")
except Exception as e:
    results["ollama"] = f"FAILED: {e}"

print("Testing Groq...")
try:
    model3 = ChatGroq(model="llama-3.1-8b-instant")
    results["groq"] = model3.invoke("Say READY if you can hear me!").content
except Exception as e:
    results["groq"] = f"FAILED: {e}"

print("\n--- Results ---")
print(f"NVIDIA: {results['nvidia']}")
print(f"Ollama: {results['ollama']}")
print(f"Groq:   {results['groq']}")