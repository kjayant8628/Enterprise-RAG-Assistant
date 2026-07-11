import os
import shutil
import time

# --- Import our custom modules ---
from document_loader import load_documents
from text_splitter import split_text_into_chunks
from embedder import get_embedding_function
# ---

from langchain_community.vectorstores import Chroma
from chromadb.config import Settings

# --- Configuration ---
PERSIST_DIRECTORY = 'chroma_db'
SOURCE_DOCUMENT = "./data/declaration.pdf" 

def main():
    """
    Main function to run the data ingestion pipeline.
    """
    client_settings = Settings(anonymized_telemetry=False)

    # Clean up old database directory if it exists
    if os.path.exists(PERSIST_DIRECTORY):
        print(f"Removing old database directory: '{PERSIST_DIRECTORY}'")
        shutil.rmtree(PERSIST_DIRECTORY)

    # --- Load and Split Documents ---
    print("--- Starting Data Ingestion ---")
    documents = load_documents(SOURCE_DOCUMENT)
    if not documents:
        print("No documents loaded. Exiting.")
        return
        
    chunks = split_text_into_chunks(documents)
    if not chunks:
        print("No chunks to process. Exiting.")
        return

    # --- Create Vector Store ---
    embedding_function = get_embedding_function()
    
    print(f"Creating vector store in '{PERSIST_DIRECTORY}' with {len(chunks)} chunks...")
    
    # Use from_documents to create and persist in one step
    db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_function,
        persist_directory=PERSIST_DIRECTORY,
        client_settings=client_settings
    )
    
    print("\n--- Data Ingestion Complete ---")
    
    # --- NEW: Verification Step ---
    print("\n--- Running Post-Ingestion Verification Test ---")
    
    # Load the persisted database
    vector_db = Chroma(
        persist_directory=PERSIST_DIRECTORY, 
        embedding_function=embedding_function,
        client_settings=client_settings
    )
    
    # Define a test query
    test_query = "What are the unalienable Rights?"
    print(f"Performing a test similarity search for the query: '{test_query}'")
    
    # Perform the search
    results = vector_db.similarity_search(test_query, k=1)
    
    if results:
        print("\n[SUCCESS] Verification successful! The database is working correctly.")
        print("Found a relevant chunk for the test query:")
        print("--------------------------------------------------")
        print(results[0].page_content)
        print("--------------------------------------------------")
    else:
        print("\n[FAILURE] Verification FAILED. The database was created, but a test search returned no results.")
        print("There is a fundamental issue with the embedding or search process.")


if __name__ == "__main__":
    main()