from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model("llama-3.1-8b-instant", model_provider="groq")
response = model.invoke("hi, how are you?")

print ("without content")

# print(response) #if you run this so first you uncomment this line and run the code, then you will see the difference both.

print ("with content")

print (response.content)