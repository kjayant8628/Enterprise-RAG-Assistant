import os
from dotenv import load_dotenv

def load_api_key():
    """
    Loads the OpenAI API key from the .env file.
    """
    # Load environment variables from a .env file
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in .env file. Please make sure it is set.")
    
    os.environ["OPENAI_API_KEY"] = api_key
    print("OpenAI API Key loaded successfully.")
    return api_key

if __name__ == '__main__':
    # This block allows you to test this file directly
    try:
        load_api_key()
    except ValueError as e:
        print(e)