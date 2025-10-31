# InboxFlow Backend - FastAPI

FastAPI backend for the InboxFlow AI Agent application.

## Features

- RESTful API with FastAPI
- Async support for high performance
- Multiple AI model support (OpenAI, Anthropic)
- Task execution system
- CORS enabled
- Automatic API documentation
- Environment-based configuration

## Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your API keys
```

## Running

Development mode with auto-reload:
```bash
python run.py
```

Or using uvicorn directly:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

```
backend/
├── app/
│   ├── models/
│   │   └── schemas.py      # Pydantic models
│   ├── routers/
│   │   ├── chat.py         # Chat endpoints
│   │   └── agent.py        # Agent task endpoints
│   ├── services/
│   │   └── ai_agent.py     # AI agent logic
│   ├── config.py           # Configuration
│   └── main.py             # FastAPI app
├── requirements.txt
├── run.py
└── .env.example
```

## Configuration

Environment variables in `.env`:

```env
OPENAI_API_KEY=your_key
ANTHROPIC_API_KEY=your_key
API_HOST=0.0.0.0
API_PORT=8000
FRONTEND_URL=http://localhost:3000
DEFAULT_MODEL=gpt-4-turbo-preview
MAX_TOKENS=2000
TEMPERATURE=0.7
```

## Adding New Features

### Adding a New Task Type

1. Add task handler in `app/services/ai_agent.py`:
```python
async def _task_custom(self, parameters: Dict[str, Any], context: Optional[str]) -> Dict[str, Any]:
    # Your task logic here
    pass
```

2. Register in `execute_task` method:
```python
elif task_type == "custom":
    return await self._task_custom(parameters, context)
```

3. Document in capabilities endpoint in `app/routers/agent.py`

### Adding a New Endpoint

Create a new router in `app/routers/` and include it in `main.py`:
```python
from app.routers import new_router
app.include_router(new_router.router, prefix="/api")
```
