from fastapi import APIRouter
from pydantic import BaseModel
from src.agents.assistant import agent

router = APIRouter(prefix="/assistant", tags=["Assistant"])


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
async def chat(request: ChatRequest):

    result = await agent.ainvoke({
        "messages": [
            {"role": "user", "content": request.message}
        ]
    })

    return {
        "response": result["messages"][-1].content
    }