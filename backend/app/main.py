from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import ChatRequest, ChatResponse
from app.router import classify_intent
from app.chains import run_chain

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],   
    allow_headers=["*"],
)

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):

    intent = classify_intent(req.message)

    response = run_chain(intent, req.message, req.user_id)

    return ChatResponse(
        intent=intent,
        response=response
    )