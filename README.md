# Local RAG with Ollama & LangChain

This is a local Retrieval-Augmented Generation (RAG) agent designed as a helpful and professional assistant for a pizza restaurant. It operates locally using Ollama for LLM inference and embeddings, with ChromaDB as the vector store.

## Tech Stack

- **LangChain**: Framework for orchestrating the RAG pipeline.
- **Ollama**: Local LLM and Embedding provider.
  - Generative Model: `llama3.2`
  - Embedding Model: `mxbai-embed-large`
- **ChromaDB**: Local vector database for storing and retrieving document embeddings.
- **Python Data Stack**: `pandas` used for processing data from CSV format.

## Data Source

The application processes local restaurant reviews from a file named `test_reviews.csv`. It reads the reviews, generates embeddings, and persists them locally into a directory named `chrome_langchain_db` upon the first execution.

## Prerequisites

1. **Python 3.x**
2. **Ollama**: You must have [Ollama](https://ollama.com/) installed and running on your machine.
3. Keep the required local models pulled in Ollama:
   ```bash
   ollama pull llama3.2
   ollama pull mxbai-embed-large
   ```
   *Note: Ensure Ollama is running. The application connects to Ollama using `http://host.docker.internal:11434` as the base url (typical for Docker/WSL to Windows Host setups). You may need to change this url in `main.py` depending on your environment.*

## Installation

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the main application script:
   ```bash
   python main.py
   ```

2. On the first run, the vector database will be populated automatically from `test_reviews.csv`. (This may take a few moments depending on your machine and the dataset size).
3. Interaction: You will be presented with a prompt: `type your question here (press q for exit):`. Ask a question related to the restaurant's reviews.
4. The system is strictly prompted to only answer based on the provided context in the reviews and to not fabricate information.
5. Enter `q` to terminate the application.
