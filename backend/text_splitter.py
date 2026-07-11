from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List
# We import the function from our previously created module
from document_loader import load_documents 

def split_text_into_chunks(documents: List[dict]) -> List[dict]:
    """
    Splits loaded documents into smaller text chunks.
    """
    print("Splitting text into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Successfully split documents into {len(chunks)} chunks.")
    return chunks

# This block allows you to test this script individually
if __name__ == '__main__':
    # --- UPDATED FILE NAME ---
    docs = load_documents("./data/declaration.pdf")
    
    if docs:
        text_chunks = split_text_into_chunks(docs)
        if text_chunks:
            print(f"\n--- Verification ---")
            print(f"Number of text chunks created: {len(text_chunks)}")
            print(f"First chunk content snippet:\n'{text_chunks[0].page_content}'\n")