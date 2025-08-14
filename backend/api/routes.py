from fastapi import APIRouter
from core.ai_brain import MemorySystem, generate_response

router = APIRouter()
memory = MemorySystem()

@router.post("/chat")
def chat(user_input: str):
    ai_response = generate_response(user_input, memory)
    memory.remember(user_input, ai_response)
    return {"response": ai_response}
