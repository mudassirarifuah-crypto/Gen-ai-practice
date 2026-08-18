from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()

data = TextLoader(r"D:\Gen ai practice\langchan+RAG\Decouments\04_langchain_overview.txt") # .txt file is in the same folder as this test.py file
docs = data.load()

template = ChatPromptTemplate.from_messages(
    [
        ("system", "explain like a teacher in short and simple sentences like a summary in 10 sentences"),
        ("human", "{data}"),
    ]
)
model = ChatNVIDIA(chat="meta/llama-3.1-8b-instruct")
prompt = template.format_prompt(data=docs[0].page_content)
response = model.invoke(prompt)
print(response.content)

