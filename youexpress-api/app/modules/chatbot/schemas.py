from typing import Optional
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=2, examples=["where is my package ?"])
    colis_id: Optional[int] = Field(None, examples=[1])


class ChatResponse(BaseModel):
    question: str
    answer: str
    colis_id: Optional[int] = None