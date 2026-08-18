from langchain_nvidia_ai_endpoints import ChatNVIDIA
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

llm = ChatNVIDIA(model="meta/llama-3.1-8b-instruct")

messages = [
    SystemMessage(content=),
]

print("Welcome to the chatbot! Type '0' to exit.")

while True:
    prompt = input("You: ")
    
    if prompt == "0":
        break
    
    messages.append(HumanMessage(content=prompt))  # pehle add karo
    
    response = llm.invoke(messages)  # phir invoke karo
    
    messages.append(response)  # directly append karo, wrap mat karo
    
    print(f"Bot: {response.content}")

print("\n--- Chat History ---")
print(messages)