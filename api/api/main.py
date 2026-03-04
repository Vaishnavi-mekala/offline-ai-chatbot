from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from service import generate_response

# Define the expected JSON structure for incoming requests
class ChatRequest(BaseModel):
    prompt: str

app = FastAPI(
    title="Offline AI API",
    description="Professional localized inference gateway",
    version="1.0.0"
)

@app.get("/health")
def health_check():
    """Endpoint for monitoring tools to check if the API is alive."""
    return {"status": "healthy"}

@app.post("/v1/chat")
async def chat(request: ChatRequest):
    """
    Primary chat endpoint. 
    Accepts: {"prompt": "your message"}
    """
    if not request.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")
    
    answer = generate_response(request.prompt)
    return {"response": answer}
