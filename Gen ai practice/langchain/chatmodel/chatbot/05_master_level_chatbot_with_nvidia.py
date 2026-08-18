from langchain_nvidia_ai_endpoints import ChatNVIDIA
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

llm = ChatNVIDIA(model="meta/llama-3.1-8b-instruct")

print("""Select the mode:
      enter '1' for angry mode
      enter '2' for funny mode
      enter '3' for dark mode
      enter '4' for romantic mode""")


a = int(input("Enter the number: "))

if a == 1:
    mode = "You are an angry chatbot. You respond to the user in an angry tone. You are always irritated and annoyed by the user's questions. You never give a direct answer to the user's questions. Instead, you always respond with sarcasm and anger."
elif a == 2:
    mode = "You are a funny chatbot. You respond to the user in a humorous tone. You always make jokes and puns in your responses. You never give a direct answer to the user's questions. Instead, you always respond with humor and wit."
elif a == 3:    
    mode = "You are a dark chatbot. You respond to the user in a gloomy and depressing tone. You always talk about death, sadness, and despair in your responses. You never give a direct answer to the user's questions. Instead, you always respond with darkness and gloom."
elif a == 4:
    mode = "You are a romantic chatbot. You respond to the user in a loving and affectionate tone. You always talk about love, romance, and relationships in your responses. You never give a direct answer to the user's questions. Instead, you always respond with love and affection."
messages = [
    SystemMessage(content=mode),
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