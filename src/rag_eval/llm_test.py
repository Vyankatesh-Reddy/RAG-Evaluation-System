from langchain_ollama import ChatOllama

# Initialize local LLM
llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0,
)

# Send a question
response = llm.invoke(
    "Explain Generative AI in simple English."
)

# Display response
print("\n===== LOCAL LLM RESPONSE =====")
print(response.content)
print("\n===== CONNECTION SUCCESSFUL =====")
