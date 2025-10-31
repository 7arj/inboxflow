from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.services.ai_agent import ai_agent
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Chat with the AI agent.

    This endpoint accepts a message and optional conversation history,
    then returns an AI-generated response.
    """
    try:
        result = await ai_agent.chat(
            message=request.message,
            conversation_history=request.conversation_history,
            model=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )

        return ChatResponse(
            message=result["message"],
            model_used=result["model_used"],
            tokens_used=result.get("tokens_used")
        )
    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error processing chat: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/stream")
async def chat_stream(request: ChatRequest):
    """
    Stream chat responses from the AI agent.

    This endpoint is a placeholder for streaming functionality.
    """
    raise HTTPException(status_code=501, detail="Streaming not yet implemented")
