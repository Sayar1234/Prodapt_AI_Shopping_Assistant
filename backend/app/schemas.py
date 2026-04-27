from pydantic import BaseModel
from typing import Optional, Dict, Any

class ChatRequest(BaseModel):
    user_id: str
    message: str

class ChatResponse(BaseModel):
    intent: str
    response: Any