from langchain_community.embeddings import HuggingFaceEmbeddings

def get_embedding_function():
    """
    Initializes and returns the HuggingFace embedding function.
    This runs entirely on your local machine.
    """
    print("Initializing local HuggingFace embedding model (all-MiniLM-L6-v2)...")
    
    # Initialize the embedding model from HuggingFace.
    # The model will be downloaded automatically the first time you run this.
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    print("HuggingFace embedding model initialized successfully.")
    return embeddings

# This block allows you to test this script individually
if __name__ == '__main__':
    embedding_function = get_embedding_function()
    
    print("\n--- Verification ---")
    print("Creating a sample embedding for the text: 'Hello, world!'")
    sample_embedding = embedding_function.embed_query("Hello, world!")
    
    print(f"Sample embedding vector (first 5 values): {sample_embedding[:5]}")
    # This model has a different dimension size than the previous ones.
    print(f"Vector dimension: {len(sample_embedding)}")
    print("\nIf you see a list of numbers, the embedder is working correctly.")