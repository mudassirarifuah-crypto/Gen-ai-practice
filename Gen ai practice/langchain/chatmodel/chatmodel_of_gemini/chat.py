from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.0-flash-lite")
response = model.invoke("hi, how are you?")
print("without content")

print(response) #if you run this so first you uncomment this line and run the code, then you will see the difference both.

print("with content")

print(response.content)