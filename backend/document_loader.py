from langchain_community.document_loaders import PyPDFLoader
from typing import List
import os

def load_documents(file_path: str) -> List[dict]:
    """
    Loads documents from a given PDF file path.
    """
    if not os.path.exists(file_path):
        print(f"Error: File not found at path: {file_path}")
        return None

    print(f"Loading document from: {file_path}")
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    print(f"Successfully loaded {len(documents)} page(s).")
    return documents

# This block allows you to test this script individually
if __name__ == '__main__':
    # --- UPDATED FILE NAME ---
    pdf_path = "./data/declaration.pdf"
    loaded_docs = load_documents(pdf_path)
    
    if loaded_docs:
        print(f"\n--- Verification ---")
        print(f"Number of documents loaded: {len(loaded_docs)}")
        first_page_content = loaded_docs[0].page_content[:300]
        print(f"First page content snippet:\n'{first_page_content}...'\n")