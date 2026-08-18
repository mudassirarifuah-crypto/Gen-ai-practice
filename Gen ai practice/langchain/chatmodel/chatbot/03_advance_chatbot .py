from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="qwen2:0.5b ") #change the model from here to test different models
massege = []
print ("Welcome to the chatbot! Type '0' to exit.")
while True:
    prompt = input("you: ")
    response = llm.invoke(prompt)
    user_message = f"you: {prompt}"
    massege.append([prompt, response])
    if prompt == "0":
        break
    bot_response = f"bot: {response}"
    massege.append([user_message, bot_response])
    print(bot_response)
    
print(massege)















