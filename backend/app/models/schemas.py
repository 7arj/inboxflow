from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class Message(BaseModel):
    """Chat message model."""
    role: str = Field(..., description="Role of the message sender (user, assistant, system)")
    content: str = Field(..., description="Content of the message")
    timestamp: Optional[datetime] = Field(default_factory=datetime.utcnow)


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str = Field(..., description="User message to send to the AI agent")
    conversation_history: Optional[List[Message]] = Field(default=[], description="Previous conversation history")
    model: Optional[str] = Field(None, description="AI model to use (optional)")
    temperature: Optional[float] = Field(None, ge=0.0, le=2.0, description="Temperature for response generation")
    max_tokens: Optional[int] = Field(None, ge=1, le=8000, description="Maximum tokens in response")


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    message: str = Field(..., description="AI agent response")
    role: str = Field(default="assistant", description="Role of the responder")
    model_used: str = Field(..., description="Model that generated the response")
    tokens_used: Optional[int] = Field(None, description="Number of tokens used")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class AgentTask(BaseModel):
    """Model for agent task execution."""
    task_type: str = Field(..., description="Type of task to execute")
    parameters: Dict[str, Any] = Field(default={}, description="Task parameters")
    context: Optional[str] = Field(None, description="Additional context for the task")


class AgentTaskResponse(BaseModel):
    """Response model for agent task execution."""
    task_id: str = Field(..., description="Unique identifier for the task")
    status: str = Field(..., description="Task status (pending, running, completed, failed)")
    result: Optional[Dict[str, Any]] = Field(None, description="Task result")
    error: Optional[str] = Field(None, description="Error message if task failed")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class HealthResponse(BaseModel):
    """Health check response."""
    status: str = "healthy"
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    version: str = "1.0.0"
