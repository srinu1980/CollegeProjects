
import requests

# Ollama local API endpoint
OLLAMA_URL = "http://localhost:11434/api/generate"

# Model downloaded using Ollama
MODEL_NAME = "llama3.2:3b"


def ask_ollama(question):

    # Prepare API request
    payload = {
        "model": MODEL_NAME,
        "prompt": question,
        "stream": False
    }

    # Send request to Ollama
    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    # Check API response
    response.raise_for_status()

    # Convert response into JSON
    result = response.json()

    # Return generated answer
    return result["response"]


if __name__ == "__main__":

    question = """
    Explain why a server may experience
    high CPU utilization.
    Give five possible reasons.
    """

    answer = ask_ollama(question)

    print("\nOLLAMA RESPONSE:\n")

    print(answer)
