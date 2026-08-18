from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(model="all-minilm:latest ")

text = "Python is a programming language."
result = embeddings.embed_query(text)
print("result:", result)
print(f"Embedding length: {len(result)}")
print(f"First 5 values: {result[:5]}")



