from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="phi3:mini")

prompt = input("you: ")

response = llm.invoke(prompt)


print(response)














