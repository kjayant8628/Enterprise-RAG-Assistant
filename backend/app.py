import os
import shutil
import typer
from typing_extensions import Annotated

# Import components
from document_loader import load_documents
from text_splitter import split_text_into_chunks
from embedder import get_embedding_function

# Import LangChain and ChromaDB
# Note: We use the updated imports to avoid "ModuleNotFoundError"
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from chromadb.config import Settings

# --- 🟢 CONFIGURATION (HARDCODED PATHS) ---
# This matches the path you provided:
PROJECT_ROOT = r"C:\Users\admiN\Desktop\HCL Internship\professional_rag_chatbot"

# We force the app to use these exact locations:
PERSIST_DIRECTORY = os.path.join(PROJECT_ROOT, "chroma_db")
SOURCE_DOCUMENT = os.path.join(PROJECT_ROOT, "data", "declaration.pdf") 
# ------------------------------------------

app = typer.Typer()

@app.command()
def ingest():
    """
    Ingests data from the source document into the ChromaDB vector store.
    """
    client_settings = Settings(anonymized_telemetry=False)
    
    # Remove old database to ensure a fresh start
    if os.path.exists(PERSIST_DIRECTORY):
        print(f"Removing old database directory: '{PERSIST_DIRECTORY}'")
        shutil.rmtree(PERSIST_DIRECTORY)

    print(f"--- Starting Data Ingestion from: {SOURCE_DOCUMENT} ---")
    
    # 1. Load
    documents = load_documents(SOURCE_DOCUMENT)
    if not documents:
        print(f"ERROR: Could not find or load file at {SOURCE_DOCUMENT}")
        return

    # 2. Split
    chunks = split_text_into_chunks(documents)
    
    # 3. Embed & Store
    embedding_function = get_embedding_function()
    
    print(f"Creating vector store in '{PERSIST_DIRECTORY}'...")
    db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_function,
        persist_directory=PERSIST_DIRECTORY,
        client_settings=client_settings
    )
    print("\n--- Data Ingestion Complete ---")
    print(f"Vector database is ready at: {PERSIST_DIRECTORY}")


@app.command()
def chat(
    model_name: Annotated[str, typer.Option(help="The name of the Ollama model to use.")] = "llama3.2"
):
    """
    Starts the interactive chat.
    """
    # Check if DB exists before starting
    if not os.path.exists(PERSIST_DIRECTORY):
        print(f"Error: Chroma DB directory not found at {PERSIST_DIRECTORY}")
        print("Please run 'python app.py ingest' first.")
        raise typer.Exit(code=1)

    client_settings = Settings(anonymized_telemetry=False)

    print("--- Initializing Chatbot ---")
    embedding_function = get_embedding_function()
    
    # Load the DB from the hardcoded path
    db = Chroma(
        persist_directory=PERSIST_DIRECTORY, 
        embedding_function=embedding_function,
        client_settings=client_settings
    )
    model = ChatOllama(model=model_name)
    
    prompt_template = ChatPromptTemplate.from_template(
        "Answer the question based only on the following context:\n\n{context}\n\n---\n\nAnswer the question: {question}"
    )

    print("\n--- Chatbot Ready! ---")
    print(f"Reading database from: {PERSIST_DIRECTORY}")
    print("Ask a question about your document. Type 'exit' to quit.")

    while True:
        query_text = input(">> ").strip()
        if query_text.lower() == 'exit':
            print("Exiting chatbot. Goodbye!")
            break
        if not query_text:
            continue
            
        print("Searching for relevant context...")
        # Search the vector DB
        results = db.similarity_search(query_text, k=3)
        
        # If DB is empty or fails, results will be empty
        if not results:
            print("Unable to find relevant context (The database might be empty).")
            continue

        context_text = "\n\n---\n\n".join([doc.page_content for doc in results])
        prompt = prompt_template.format(context=context_text, question=query_text)
        
        print("Generating response...")
        response_text = model.invoke(prompt)
        print("\n" + response_text.content + "\n")

if __name__ == "__main__":
    app()