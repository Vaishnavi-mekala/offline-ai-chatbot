from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # Import this
from pydantic import BaseModel
from service import generate_response

app = FastAPI()

# Add this block to allow your website to talk to the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows all origins for local dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    prompt: str

@app.post("/chat")
async def chat(request: ChatRequest):
    reply = generate_response(request.prompt)
    return {"response": reply}
