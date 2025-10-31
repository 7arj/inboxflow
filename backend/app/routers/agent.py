from fastapi import APIRouter, HTTPException
from app.models.schemas import AgentTask, AgentTaskResponse
from app.services.ai_agent import ai_agent
import logging
import uuid

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/agent", tags=["agent"])


@router.post("/task", response_model=AgentTaskResponse)
async def execute_task(task: AgentTask) -> AgentTaskResponse:
    """
    Execute a specific agent task.

    This endpoint allows you to execute specific tasks like summarization,
    analysis, content generation, etc.
    """
    task_id = str(uuid.uuid4())

    try:
        result = await ai_agent.execute_task(
            task_type=task.task_type,
            parameters=task.parameters,
            context=task.context
        )

        return AgentTaskResponse(
            task_id=task_id,
            status="completed",
            result=result
        )
    except ValueError as e:
        logger.error(f"Invalid task: {str(e)}")
        return AgentTaskResponse(
            task_id=task_id,
            status="failed",
            error=str(e)
        )
    except Exception as e:
        logger.error(f"Error executing task: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/capabilities")
async def get_capabilities():
    """
    Get the list of available agent capabilities.

    Returns information about what tasks the agent can perform.
    """
    return {
        "capabilities": [
            {
                "name": "chat",
                "description": "Have a conversation with the AI agent",
                "endpoint": "/chat"
            },
            {
                "name": "summarize",
                "description": "Summarize text content",
                "endpoint": "/agent/task",
                "parameters": ["text"]
            },
            {
                "name": "analyze",
                "description": "Analyze text with specified analysis type",
                "endpoint": "/agent/task",
                "parameters": ["text", "analysis_type"]
            },
            {
                "name": "generate",
                "description": "Generate content based on a prompt",
                "endpoint": "/agent/task",
                "parameters": ["prompt"]
            }
        ]
    }
