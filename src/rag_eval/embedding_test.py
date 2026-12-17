from langchain_ollama import OllamaEmbeddings

#Initialize local embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"

)
# Convert text into a vector
text = "Generative AI creates new content"
vector =embeddings.embed_query(text)


# Display results
print("Original text:", text)
print("Vector dimensions:", len(vector))
print("First 10 vector values:", vector[:10])

print("\n===== EMBEDDING SUCCESSFUL =====")
