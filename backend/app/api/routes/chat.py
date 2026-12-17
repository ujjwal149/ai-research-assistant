from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm_service import generate_response
from app.core.config import GROQ_MODEL

router = APIRouter()

@router.post(
    "/chat",
    response_model=ChatResponse,
    tags=["Chat"]
)

async def chat(request: ChatRequest):

    try:
        answer = await generate_response(request.message)

        return ChatResponse(
            answer = answer,
            model= GROQ_MODEL
        )

    except RuntimeError as error: 
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except Exception as error: 
        print(f"Groq API error: {error}")

        raise HTTPException(
            status_code=502,
            detail="Faild to generate AI response."
        )