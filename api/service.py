import ollama
import os
import logging

# 1. Setup Logging
# This helps you track errors and performance in the Docker logs
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("AI-Service")

# 2. Configuration
# We use environment variables so you don't have to hardcode IPs
MODEL_NAME = os.getenv("MODEL_NAME", "phi3")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://model:11434")

# Initialize the client
# 'model' is the hostname defined in your docker-compose.yml
client = ollama.Client(host=OLLAMA_HOST)

def generate_response(prompt: str):
    """
    Core logic layer that communicates with the LLM.
    """
    try:
        logger.info(f"Processing request for model: {MODEL_NAME}")
        
        # chat() is more versatile than generate() because it handles conversation history
        response = client.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system", 
                    "content": "You are a professional AI assistant running on a local offline server. Be concise and accurate."
                },
                {
                    "role": "user", 
                    "content": prompt
                }
            ],
            options={
                "temperature": 0.7, # Controls randomness (0.0 = deterministic, 1.0 = creative)
                "num_ctx": 4096     # The size of the 'memory' or context window
            }
        )
        
        # Extract just the text content from the response object
        return response["message"]["content"]

    except Exception as e:
        logger.error(f"AI Inference Error: {str(e)}")
        return f"Error: The AI service is currently unreachable. (Details: {str(e)})"
