from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_models import ChatOllama
from embedder import get_embedding_function
import os
from chromadb.config import Settings

# --- Configuration ---
CHROMA_PATH = "chroma_db"
PROMPT_TEMPLATE = """
Answer the question based only on the following context:

{context}

---

Answer the question based on the above context: {question}
"""

def main():
    if not os.path.exists(CHROMA_PATH):
        print(f"Error: Chroma DB directory not found. Please run ingest.py first.")
        return

    client_settings = Settings(anonymized_telemetry=False)

    print("--- Initializing Chatbot ---")
    embedding_function = get_embedding_function()
    
    db = Chroma(
        persist_directory=CHROMA_PATH, 
        embedding_function=embedding_function,
        client_settings=client_settings
    )
    
    model = ChatOllama(model="llama3.2")
    
    print("\n--- Chatbot Ready! ---")
    print("Ask a question about your document. Type 'exit' to quit.")

    while True:
        try:
            query_text = input(">> ").strip()
            if query_text.lower() == 'exit':
                break
            if not query_text:
                continue
                
            print("Searching for relevant context...")
            results = db.similarity_search(query_text, k=3)
            
            if not results:
                print("Unable to find relevant context.\n")
                continue

            context_text = "\n\n---\n\n".join([doc.page_content for doc in results])
            
            # --- NEW: Print the context we found ---
            print("\n--- CONTEXT SENT TO LLM ---")
            print(context_text)
            print("---------------------------\n")

            prompt_template = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
            prompt = prompt_template.format(context=context_text, question=query_text)
            
            print("Generating response...")
            response_text = model.invoke(prompt)
            print("\n" + response_text.content + "\n")
        
        except KeyboardInterrupt:
            print("\nExiting chatbot. Goodbye!")
            break

if __name__ == "__main__":
    main()