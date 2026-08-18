from langchain_ollama import OllamaEmbeddings
 
embeddings = OllamaEmbeddings(model="all-minilm:latest ")

text1 = "Python is a programming language."
text2 = "I love eating pizza."

result1 = embeddings.embed_query(text1)
result2 = embeddings.embed_query(text2)

print(f"Text1 first 5: {result1[:5]}")
print(f"Text2 first 5: {result2[:5]}")
