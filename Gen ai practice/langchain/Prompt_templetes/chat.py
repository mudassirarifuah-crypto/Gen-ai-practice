from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()

model = ChatNVIDIA(model="meta/llama-3.1-8b-instruct")
history = [("system", "act as a teacher. answer in short and simple sentences.")]

while True:
    input_data = input("Enter your data: ")
    if input_data == "0":
        break

    history.append(("human", input_data))

    template = ChatPromptTemplate.from_messages(history)
    chain = template | model
    response = chain.invoke({})

    print(response.content)
    history.append(("assistant", response.content))  # remember AI reply too0