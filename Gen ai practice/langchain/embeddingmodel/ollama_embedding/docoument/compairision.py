from langchain_ollama import OllamaEmbeddings
 
embeddings = OllamaEmbeddings(model="all-minilm:latest ")

text1 = ["Python is a programming language.",
         "I love eating pizza.",
         "The weather is nice today.",
         "I enjoy hiking in the mountains.",]

result1 = embeddings.embed_documents(text1)


print(f"Text1 first 5: {result1[:5]}")
print(f"Text1 length: {len(result1)}")
# print(f"Text2 first 5: {result2[:5]}")
