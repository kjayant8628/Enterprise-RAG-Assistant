Local RAG Chatbot with Ollama & LangChain
This project is a high-performance, privacy-first command-line application built with Python. It provides a robust Retrieval-Augmented Generation (RAG) pipeline to interact with and ask questions about your local documents, using a large language model that runs entirely on your machine.

Core Technologies & Features
Frameworks: Built with LangChain for orchestrating the RAG pipeline and Typer for a clean, professional command-line interface (CLI).

Architecture: Implements a full Retrieval-Augmented Generation (RAG) pipeline, ensuring answers are grounded in the provided document context.

Local-First & Private: All components, including the language model and embeddings, run locally. No data ever leaves your machine.

LLM Integration: Seamlessly connects to local LLMs like Llama 3.2, Mistral, etc., through the Ollama service.

Vector Database: Uses ChromaDB for efficient, local storage and retrieval of document embeddings.

Document Processing:

Loads PDF documents using PyPDFLoader.

Intelligently splits documents into manageable chunks for effective retrieval using RecursiveCharacterTextSplitter.

Embedding Model: Utilizes a high-quality HuggingFace sentence-transformer model (all-MiniLM-L6-v2) to generate text embeddings locally.

CLI Interface: A user-friendly command-line interface with distinct commands for ingest and chat operations.

Verification: The ingestion process includes a post-ingestion verification test to ensure the database is created and is searchable.

Setup and Installation
Clone the repository or download the project files.

Navigate to the project directory:

cd path/to/your_project_directory

Create and activate a Python virtual environment:

# Create the environment
python -m venv venv

# Activate on Windows (PowerShell)
.\venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate

Install all required packages:

pip install "typer[all]" langchain-community chromadb pypdf sentence-transformers "ollama" python-dotenv requests

Set Up Local LLM (Ollama):

First, ensure the Ollama application is downloaded, installed, and running on your machine.

Pull the language model you wish to use. The default is llama3.2.

# Run this in your terminal
ollama pull llama3.2

You can also use the included pull_model.py script as an alternative.

Place Your Document:

Create a data directory in the project root if it doesn't exist.

Place the PDF file you want the chatbot to read into the data/ directory. The project is pre-configured to use ./data/declaration.pdf.

CLI Command Documentation
The application is operated via the command-line interface provided by app.py.

Data Pipeline
Ingest Document
Command: python app.py ingest

Description: Runs the complete data ingestion pipeline. It will delete any old database, load the source document, split it into chunks, generate embeddings, and create a new ChromaDB vector store in the chroma_db directory.

Success Response (Console Output):

Removing old database directory: 'chroma_db'
--- Starting Data Ingestion ---
Loading document from: ./data/declaration.pdf
Splitting text into chunks...
Successfully split documents into ... chunks.
Initializing local HuggingFace embedding model (all-MiniLM-L6-v2)...
Creating vector store in 'chroma_db' with ... chunks...

--- Data Ingestion Complete ---

--- Running Post-Ingestion Verification Test ---
Performing a test similarity search for the query: '...'
[SUCCESS] Verification successful! The database is working correctly.

Prerequisites: This command must be run successfully at least once before you can use the chat command.

Chat Interface
Start Interactive Chat Session
Command: python app.py chat

Description: Initializes and starts the interactive RAG chatbot. It loads the existing ChromaDB database and connects to the Ollama model to answer questions based on the ingested document.

Options:

--model-name TEXT: Specify which Ollama model to use. Defaults to llama3.2.

# Example using a different model
python app.py chat --model-name="mistral"

Interaction:

The CLI will prompt you with >>.

Type your question and press Enter. The bot will find relevant context and generate a response.

Type exit to quit the session.

Error Responses:

If the chroma_db directory is not found, it will print an error and exit, instructing you to run the ingest command first.

Error: Chroma DB directory not found at path 'chroma_db'. Please run 'python app.py ingest' first.
