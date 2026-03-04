from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from service import generate_response

app = FastAPI(title="Offline AI Gateway")

# --- THIS SECTION ALLOWS YOUR WEBSITE TO TALK TO THE API ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows any website to connect (good for local testing)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    prompt: str

@app.get("/health")
def health():
    return {"status": "online"}

@app.post("/chat")
async def chat(request: ChatRequest):
    if not request.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt is empty")
    
    reply = generate_response(request.prompt)
    return {"response": reply}
