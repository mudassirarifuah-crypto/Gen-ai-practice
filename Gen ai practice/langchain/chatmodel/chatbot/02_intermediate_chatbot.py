from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="qwen2:0.5b ")
print ("Welcome to the chatbot! Type '0' to exit.")
while True:
    prompt = input("you: ")
    response = llm.invoke(prompt)
    if prompt == "0":
        break
    print(response)




















# print ("Testing of a qwen2:0.5b model")
# llm1 = OllamaLLM(model="qwen2:0.5b ")

# response1 = llm1.invoke("hi")

# print(response1)

# print ("Testing of a mistral:7b model")
# llm2 = OllamaLLM(model="mistral:7b")

# response2 = llm2.invoke("hi")

# print(response2)

# print ("Testing of a gemma4:e4b model")
# llm3 = OllamaLLM(model="gemma4:e4b")

# response3 = llm3.invoke("hi")

# print(response3)