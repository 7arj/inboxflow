# Setup Guide - InboxFlow AI Agent

Complete setup guide for the InboxFlow full-stack AI agent project.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Backend Setup](#backend-setup)
3. [Frontend Setup](#frontend-setup)
4. [Docker Setup](#docker-setup)
5. [Getting API Keys](#getting-api-keys)
6. [Troubleshooting](#troubleshooting)

## Prerequisites

### Required Software

- **Python 3.9 or higher**
  - Check: `python --version`
  - Download: https://www.python.org/downloads/

- **Node.js 18 or higher**
  - Check: `node --version`
  - Download: https://nodejs.org/

- **Git** (for cloning)
  - Check: `git --version`
  - Download: https://git-scm.com/

### Optional

- **Docker & Docker Compose** (for containerized setup)
  - Check: `docker --version` and `docker-compose --version`
  - Download: https://www.docker.com/

## Backend Setup

### Step 1: Navigate to Backend Directory

```bash
cd backend
```

### Step 2: Create Virtual Environment

**On macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI
- Uvicorn
- OpenAI SDK
- Anthropic SDK
- And other dependencies

### Step 4: Configure Environment

```bash
cp .env.example .env
```

Edit `.env` file:
```env
# Required: At least one API key
OPENAI_API_KEY=sk-your_openai_key_here
ANTHROPIC_API_KEY=your_anthropic_key_here

# Optional (defaults shown)
API_HOST=0.0.0.0
API_PORT=8000
FRONTEND_URL=http://localhost:3000
DEFAULT_MODEL=gpt-4-turbo-preview
MAX_TOKENS=2000
TEMPERATURE=0.7
```

### Step 5: Run Backend

```bash
python run.py
```

You should see:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 6: Test Backend

Open browser and visit:
- API docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## Frontend Setup

### Step 1: Navigate to Frontend Directory

Open a new terminal window:
```bash
cd frontend
```

### Step 2: Install Dependencies

```bash
npm install
```

This will install:
- Next.js
- React
- TypeScript
- Tailwind CSS
- And other dependencies

### Step 3: Configure Environment

```bash
cp .env.local.example .env.local
```

Edit `.env.local` (usually the default is fine):
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Step 4: Run Frontend

```bash
npm run dev
```

You should see:
```
  ▲ Next.js 14.0.4
  - Local:        http://localhost:3000
  - Ready in 2.3s
```

### Step 5: Test Frontend

Open browser and visit: http://localhost:3000

You should see the InboxFlow chat interface.

## Docker Setup

If you prefer using Docker:

### Step 1: Create Environment File

Create `.env` in the root directory:
```env
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
```

### Step 2: Build and Run

```bash
docker-compose up --build
```

This will:
- Build both backend and frontend containers
- Start both services
- Backend available at http://localhost:8000
- Frontend available at http://localhost:3000

### Step 3: Stop Services

```bash
docker-compose down
```

## Getting API Keys

### OpenAI API Key

1. Go to https://platform.openai.com/
2. Sign up or log in
3. Navigate to API keys section
4. Click "Create new secret key"
5. Copy the key (starts with `sk-`)
6. Add to `.env` file

**Models available:**
- gpt-4-turbo-preview
- gpt-4
- gpt-3.5-turbo

### Anthropic API Key

1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Navigate to API keys section
4. Create a new API key
5. Copy the key
6. Add to `.env` file

**Models available:**
- claude-3-opus
- claude-3-sonnet
- claude-3-haiku

## Troubleshooting

### Backend Issues

**Problem: `ModuleNotFoundError`**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Reinstall dependencies
pip install -r requirements.txt
```

**Problem: Port 8000 already in use**
```bash
# Find and kill process using port 8000
# On macOS/Linux:
lsof -ti:8000 | xargs kill -9

# On Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**Problem: API key errors**
- Make sure you have a valid API key
- Check that `.env` file is in the `backend` directory
- Ensure no extra spaces in the `.env` file

### Frontend Issues

**Problem: `npm install` fails**
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

**Problem: Port 3000 already in use**
```bash
# On macOS/Linux:
lsof -ti:3000 | xargs kill -9

# On Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Or use a different port:
PORT=3001 npm run dev
```

**Problem: Cannot connect to backend**
- Make sure backend is running on port 8000
- Check `NEXT_PUBLIC_API_URL` in `.env.local`
- Check browser console for CORS errors

### Docker Issues

**Problem: Permission denied**
```bash
# Run with sudo (Linux)
sudo docker-compose up

# Or add user to docker group
sudo usermod -aG docker $USER
```

**Problem: Cannot connect between containers**
- Make sure both containers are in the same network
- Check `docker-compose.yml` configuration
- Verify environment variables are set correctly

## Verification Steps

### 1. Backend Health Check

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T00:00:00",
  "version": "1.0.0"
}
```

### 2. Test Chat API

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!"}'
```

### 3. Test Frontend

1. Open http://localhost:3000
2. Type a message
3. You should receive a response from the AI

## Next Steps

Once everything is set up:

1. Read the main [README.md](README.md) for feature documentation
2. Explore the API documentation at http://localhost:8000/docs
3. Try different AI models by changing `DEFAULT_MODEL` in `.env`
4. Customize the frontend in `frontend/src/components/`
5. Add new agent tasks in `backend/app/services/ai_agent.py`

## Getting Help

If you encounter issues:

1. Check the error messages carefully
2. Verify all prerequisites are installed
3. Make sure API keys are valid
4. Check that both services are running
5. Review the logs in the terminal

For more help, check the project documentation or open an issue.
