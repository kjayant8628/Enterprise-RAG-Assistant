import requests
import json

def pull_model(model_name: str):
    """
    Sends a direct API request to a running Ollama service to pull a model.
    """
    url = "http://127.0.0.1:11434/api/pull"
    data = {"name": model_name, "stream": True}

    print(f"--- Starting to pull model: {model_name} ---")
    print("This may take several minutes. Please be patient...")

    try:
        # The 'stream=True' argument allows us to get real-time progress
        response = requests.post(url, json=data, stream=True)
        response.raise_for_status()  # Raise an exception for bad status codes (like 404)

        for line in response.iter_lines():
            if line:
                # Each line is a separate JSON object, decode it and print the status
                chunk = json.loads(line.decode('utf-8'))
                if "status" in chunk:
                    # The end='\r' makes the line overwrite itself for a clean progress bar
                    print(f"Status: {chunk['status']}", end='\r') 
                
                # If there's progress data, show a percentage
                if "total" in chunk and "completed" in chunk:
                    percent = (chunk['completed'] / chunk['total']) * 100
                    print(f"Status: Downloading... {percent:.2f}%", end='\r')

        print("\n--- Model pull completed successfully! ---")

    except requests.exceptions.ConnectionError:
        print("\n[ERROR] Could not connect to the Ollama service.")
        print("Please make sure the Ollama application is running (check for the icon in your system tray).")
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")

if __name__ == "__main__":
    pull_model("llama3.2")