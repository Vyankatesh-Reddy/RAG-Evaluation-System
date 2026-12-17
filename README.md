# Local RAG Evaluation System



A learning project to build a local Retrieval-Augmented Generation (RAG) system using free and open-source tools.



## Technology Stack



- Python

- UV

- LangChain

- Ollama

- Qwen 2.5 3B

- Nomic Embed Text

- ChromaDB

- PyPDF



## Current Features



- Local LLM connection test

- Text embedding generation

- Text document loading using LangChain

- Local model execution through Ollama



## Setup



1. Install Python 3.11 or later.

2. Install UV.

3. Install Ollama.

4. Run `uv sync` to install dependencies.



## Run the Tests



```bash

uv run python -m rag_eval.llm_test

uv run python -m rag_eval.embedding_test

uv run python -m rag_eval.document_loader

```



## Development Status



This project is under development. Document chunking, vector storage, retrieval, RAG answer generation, and evaluation metrics are planned next.



## License



License not yet specified.
