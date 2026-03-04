import ollama
import os
import logging

# Setup basic logging for production monitoring
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration via environment variables (industry standard)
MODEL_NAME = os.getenv("MODEL_NAME", "phi3")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://model:11434")

# Initialize the Ollama client
client = ollama.Client(host=OLLAMA_HOST)

def generate_response(prompt: str):
    """
    Logic abstraction: Sends a user prompt to the local LLM 
    and returns the cleaned string response.
    """
    try:
        logger.info(f"Sending request to model: {MODEL_NAME}")
        
        response = client.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system", 
                    "content": "You are a professional, helpful assistant running on an offline server."
                },
                {
                    "role": "user", 
                    "content": prompt
                }
            ],
            options={
                "temperature": 0.7,  # Balanced creativity/accuracy
                "num_ctx": 4096      # Context window size
            }
        )
        
        return response["message"]["content"]

    except Exception as e:
        logger.error(f"Inference Error: {str(e)}")
        return "Service temporarily unavailable. Please check model connectivity."
