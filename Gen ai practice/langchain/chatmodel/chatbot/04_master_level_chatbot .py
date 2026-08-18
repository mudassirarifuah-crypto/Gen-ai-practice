from langchain_ollama import OllamaLLM
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
llm = OllamaLLM(model="gemma4:e4b") #change the model from here to test different models
Massege = [
    SystemMessage(content="You are a Comedian."),
]
print ("Welcome to the chatbot! Type '0' to exit.")
while True:
    prompt = input("you: ")
    response = llm.invoke(Massege)
    Massege.append(HumanMessage(content=prompt))
    Massege.append(AIMessage(content=response))
    if prompt == "0":
        break
    print(response)

print(Massege)















