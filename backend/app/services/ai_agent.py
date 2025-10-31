from typing import List, Optional, Dict, Any
from openai import OpenAI
from anthropic import Anthropic
import logging
from app.config import settings
from app.models.schemas import Message

logger = logging.getLogger(__name__)


class AIAgent:
    """AI Agent service for handling chat and task execution."""

    def __init__(self):
        """Initialize AI agent with API clients."""
        self.openai_client = None
        self.anthropic_client = None

        if settings.openai_api_key:
            self.openai_client = OpenAI(api_key=settings.openai_api_key)

        if settings.anthropic_api_key:
            self.anthropic_client = Anthropic(api_key=settings.anthropic_api_key)

    async def chat(
        self,
        message: str,
        conversation_history: Optional[List[Message]] = None,
        model: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Process a chat message using the AI agent.

        Args:
            message: User message to process
            conversation_history: Previous conversation messages
            model: AI model to use (optional)
            temperature: Response temperature (optional)
            max_tokens: Maximum tokens in response (optional)

        Returns:
            Dictionary containing response and metadata
        """
        model = model or settings.default_model
        temperature = temperature or settings.temperature
        max_tokens = max_tokens or settings.max_tokens
        conversation_history = conversation_history or []

        try:
            # Build messages list
            messages = []

            # Add conversation history
            for msg in conversation_history:
                messages.append({
                    "role": msg.role,
                    "content": msg.content
                })

            # Add current message
            messages.append({
                "role": "user",
                "content": message
            })

            # Choose provider based on model
            if "gpt" in model.lower() or "o1" in model.lower():
                response = await self._chat_openai(messages, model, temperature, max_tokens)
            elif "claude" in model.lower():
                response = await self._chat_anthropic(messages, model, temperature, max_tokens)
            else:
                # Default to OpenAI
                response = await self._chat_openai(messages, model, temperature, max_tokens)

            return response

        except Exception as e:
            logger.error(f"Error in chat: {str(e)}")
            raise

    async def _chat_openai(
        self,
        messages: List[Dict[str, str]],
        model: str,
        temperature: float,
        max_tokens: int
    ) -> Dict[str, Any]:
        """Chat using OpenAI API."""
        if not self.openai_client:
            raise ValueError("OpenAI API key not configured")

        try:
            response = self.openai_client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )

            return {
                "message": response.choices[0].message.content,
                "model_used": model,
                "tokens_used": response.usage.total_tokens if response.usage else None
            }
        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            raise

    async def _chat_anthropic(
        self,
        messages: List[Dict[str, str]],
        model: str,
        temperature: float,
        max_tokens: int
    ) -> Dict[str, Any]:
        """Chat using Anthropic Claude API."""
        if not self.anthropic_client:
            raise ValueError("Anthropic API key not configured")

        try:
            # Anthropic requires system messages to be separate
            system_message = None
            conversation_messages = []

            for msg in messages:
                if msg["role"] == "system":
                    system_message = msg["content"]
                else:
                    conversation_messages.append(msg)

            kwargs = {
                "model": model,
                "messages": conversation_messages,
                "temperature": temperature,
                "max_tokens": max_tokens
            }

            if system_message:
                kwargs["system"] = system_message

            response = self.anthropic_client.messages.create(**kwargs)

            return {
                "message": response.content[0].text,
                "model_used": model,
                "tokens_used": response.usage.input_tokens + response.usage.output_tokens
            }
        except Exception as e:
            logger.error(f"Anthropic API error: {str(e)}")
            raise

    async def execute_task(
        self,
        task_type: str,
        parameters: Dict[str, Any],
        context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Execute a specific agent task.

        Args:
            task_type: Type of task to execute
            parameters: Task-specific parameters
            context: Additional context for the task

        Returns:
            Dictionary containing task results
        """
        logger.info(f"Executing task: {task_type}")

        try:
            # Example task handlers
            if task_type == "summarize":
                return await self._task_summarize(parameters, context)
            elif task_type == "analyze":
                return await self._task_analyze(parameters, context)
            elif task_type == "generate":
                return await self._task_generate(parameters, context)
            else:
                raise ValueError(f"Unknown task type: {task_type}")

        except Exception as e:
            logger.error(f"Error executing task: {str(e)}")
            raise

    async def _task_summarize(self, parameters: Dict[str, Any], context: Optional[str]) -> Dict[str, Any]:
        """Summarize text using AI."""
        text = parameters.get("text", "")
        prompt = f"Please provide a concise summary of the following text:\n\n{text}"

        if context:
            prompt = f"{context}\n\n{prompt}"

        result = await self.chat(prompt)
        return {"summary": result["message"]}

    async def _task_analyze(self, parameters: Dict[str, Any], context: Optional[str]) -> Dict[str, Any]:
        """Analyze text using AI."""
        text = parameters.get("text", "")
        analysis_type = parameters.get("analysis_type", "general")

        prompt = f"Please analyze the following text ({analysis_type} analysis):\n\n{text}"

        if context:
            prompt = f"{context}\n\n{prompt}"

        result = await self.chat(prompt)
        return {"analysis": result["message"]}

    async def _task_generate(self, parameters: Dict[str, Any], context: Optional[str]) -> Dict[str, Any]:
        """Generate content using AI."""
        prompt = parameters.get("prompt", "")

        if context:
            prompt = f"{context}\n\n{prompt}"

        result = await self.chat(prompt)
        return {"generated_content": result["message"]}


# Singleton instance
ai_agent = AIAgent()
