from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model="llama-3.1-8b-instant")
response = model.invoke("hi, how are you?")

print("without content")

# print(response) #if you run this so first you uncomment this line and run the code, then you will see the difference both.

print("with content")

print(response.content)
