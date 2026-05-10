# ResearchAI - Step-by-Step Implementation Guide

## 🚀 Quick Start (30 minutes)

### Step 1: Set Up Environment Variables

1. Copy the environment template:
```bash
cd backend
cp .env.example .env
```

2. Edit `.env` and fill in your API keys:
```bash
# For OpenAI (Recommended)
OPENAI_API_KEY=sk-...

# For Free Alternatives:
# Option A: Use Groq (Free, Fast)
GROQ_API_KEY=gsk_...

# For Live Data:
NEWS_API_KEY=your_key_from_newsapi.org
WEATHER_API_KEY=your_key_from_openweathermap.org
```

### Step 2: Install Enhanced Dependencies

```bash
# Install new dependencies
pip install -r requirements-enhanced.txt

# Or if you want to be careful:
pip install newsapi-python yfinance python-dotenv groq
```

### Step 3: Update Main Application

Replace your `backend/app/main.py` import section:

```python
from fastapi import FastAPI, HTTPException, BackgroundTasks, WebSocket, WebSocketDisconnect, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from typing import Optional, Dict, Any
from datetime import datetime
import asyncio
import json
import logging
import re
from pydantic import BaseModel
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from .agents.coordinator import Coordinator
from .agents.planner_agent import PlannerAgent
from .agents.research_agent import ResearchAgent
from .agents.analyzer_agent import AnalyzerAgent
from .agents.writer_agent import WriterAgent
from .agents.reviewer_agent import ReviewerAgent
from .agents.news_agent import NewsAgent          # NEW
from .agents.weather_agent import WeatherAgent    # NEW
from .agents.economy_agent import EconomyAgent    # NEW
from .models.llm_manager_improved import LLMManager  # UPDATED
from .rag.vector_store import VectorStore
from .rag.document_processor import DocumentProcessor
from .utils.logger import get_logger
```

### Step 4: Update Startup Event

Modify the `@app.on_event("startup")` function:

```python
@app.on_event("startup")
async def startup_event():
    """Initialize components on startup"""
    global llm_manager, vector_store, document_processor, coordinator
    
    logger.info("Starting Multi-Agent AI Research Assistant...")
    
    # Initialize LLM with real provider
    provider = os.getenv("LLM_PROVIDER", "openai")
    model = os.getenv("LLM_MODEL", "gpt-4")
    
    llm_manager = LLMManager(model_type=model, provider=provider)
    
    vector_store = VectorStore()
    document_processor = DocumentProcessor()
    
    # Initialize agents
    planner = PlannerAgent(llm_manager)
    researcher = ResearchAgent(llm_manager, vector_store, document_processor)
    analyzer = AnalyzerAgent(llm_manager)
    writer = WriterAgent(llm_manager)
    reviewer = ReviewerAgent(llm_manager)
    
    # NEW: Initialize specialized agents
    news_agent = NewsAgent(llm_manager)
    weather_agent = WeatherAgent(llm_manager)
    economy_agent = EconomyAgent(llm_manager)
    
    # Initialize coordinator with all agents
    coordinator = Coordinator(
        planner, 
        researcher, 
        analyzer, 
        writer, 
        reviewer,
        llm_manager,
        news_agent=news_agent,
        weather_agent=weather_agent,
        economy_agent=economy_agent
    )
    
    logger.info("All components initialized successfully!")
```

### Step 5: Test the Backend

```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Check health endpoint:
```bash
curl http://localhost:8000/api/health
```

Expected output:
```json
{
  "status": "healthy",
  "components": {
    "llm_manager": true,
    "vector_store": true,
    "document_processor": true,
    "coordinator": true
  }
}
```

### Step 6: Test Frontend Connection

1. Start frontend (if not running):
```bash
cd frontend
npm start
```

2. Open http://localhost:3000 in browser

3. Send test message and verify you see responses (not error)

---

## 📚 Detailed Implementation (Per Feature)

### Feature 1: Real LLM Integration

**File**: `backend/app/models/llm_manager_improved.py` (Already created)

**Test it**:
```python
import asyncio
from backend.app.models.llm_manager_improved import LLMManager

async def test():
    llm = LLMManager(provider="openai")  # Uses env var
    response = await llm.generate("What is AI in one sentence?")
    print(response)

asyncio.run(test())
```

**Fallback Strategy**:
- Primary: OpenAI (requires API key)
- Fallback 1: Groq (free tier available)
- Fallback 2: Local model (requires GPU)
- Fallback 3: Demo mode (always works)

---

### Feature 2: Live News Integration

**File**: `backend/app/agents/news_agent.py` (Already created)

**Usage in Coordinator**:
```python
# In coordinator.py, add to __init__:
self.news_agent = news_agent

# In process_query, add:
if "news" in query.lower() or "recent" in query.lower():
    news_data = await self.news_agent.process({"query": query})
    # Merge into research findings
```

**Test**:
```bash
curl "http://localhost:8000/api/research?query=artificial+intelligence+news"
```

---

### Feature 3: Source Citation System

**File to create**: `backend/app/models/citation_manager.py`

```python
from typing import List, Dict
from pydantic import BaseModel

class Citation(BaseModel):
    title: str
    source: str
    url: str
    published_at: str
    type: str  # news, paper, api, database
    confidence: float

class CitationManager:
    def __init__(self):
        self.citations: List[Citation] = []
    
    def add_citation(self, citation: Citation):
        self.citations.append(citation)
    
    def get_markdown_citations(self) -> str:
        """Get citations formatted as markdown"""
        md = "## Sources\n\n"
        for i, cite in enumerate(self.citations, 1):
            md += f"[{i}] **{cite.title}**\n"
            md += f"    Source: {cite.source}\n"
            md += f"    URL: {cite.url}\n"
            if cite.published_at:
                md += f"    Published: {cite.published_at}\n"
            md += "\n"
        return md
    
    def get_json_citations(self) -> List[Dict]:
        """Get citations as JSON"""
        return [c.dict() for c in self.citations]
```

---

### Feature 4: Streaming Responses

**Update `main.py`**:

```python
@app.post("/api/research/stream")
async def start_research_stream(query: str, complexity: str = "medium"):
    """Stream research results as they're generated"""
    
    if not coordinator:
        raise HTTPException(status_code=500, detail="System not ready")
    
    async def generate():
        try:
            # Stream updates from coordinator
            async for update in coordinator.process_query_stream(
                query, 
                {"complexity": complexity}
            ):
                yield f"data: {json.dumps(update)}\n\n"
        except Exception as e:
            logger.error(f"Stream error: {str(e)}")
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
    
    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )
```

**Update `coordinator.py`**:

```python
async def process_query_stream(self, query: str, context: Optional[Dict] = None):
    """Stream results from each phase"""
    
    yield {
        "type": "status",
        "phase": "starting",
        "message": "Initializing research..."
    }
    
    # Phase 1: Planning
    yield {"type": "phase", "phase": "planning", "progress": 10}
    plan = await self.planner.process({"query": query})
    
    # Phase 2: Research
    yield {"type": "phase", "phase": "research", "progress": 30}
    research = await self.researcher.process({
        "query": query,
        "plan": plan
    })
    yield {"type": "findings", "findings": research.get("findings", [])}
    
    # ... continue for other phases
    
    yield {
        "type": "completed",
        "status": "completed",
        "task_id": task_id
    }
```

---

### Feature 5: Database Integration (Optional)

**Create `backend/database.py`**:

```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite+aiosqlite:///./research_ai.db"
)

engine = create_async_engine(DATABASE_URL, echo=True)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()

async def get_session() -> AsyncSession:
    async with async_session() as session:
        yield session
```

**Create `backend/models/database_models.py`**:

```python
from sqlalchemy import Column, String, DateTime, JSON, Float
from sqlalchemy.sql import func
from database import Base

class ResearchTask(Base):
    __tablename__ = "research_tasks"
    
    task_id = Column(String, primary_key=True)
    query = Column(String)
    status = Column(String)
    findings = Column(JSON)
    report = Column(JSON)
    citations = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    execution_time = Column(Float)  # in seconds
```

---

## 🧪 Testing Endpoints

### 1. Health Check
```bash
curl http://localhost:8000/api/health
```

### 2. Chat Endpoint
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"query":"What is AI?"}'
```

### 3. Research Endpoint
```bash
curl -X POST "http://localhost:8000/api/research?query=Impact%20of%20AI%20on%20healthcare"
```

### 4. Stream Endpoint
```bash
curl -N http://localhost:8000/api/research/stream?query=recent%20AI%20news
```

### 5. Get Research Status
```bash
curl http://localhost:8000/api/research/{task_id}
```

### 6. Download Report
```bash
curl http://localhost:8000/api/report/{task_id}/download?format=md \
  -o report.md
```

---

## 📊 Performance Optimization Tips

### 1. Add Caching (Redis)
```python
import redis.asyncio as redis
from functools import wraps
import json

cache = redis.from_url("redis://localhost:6379")

async def cache_result(ttl=3600):
    def decorator(func):
        async def wrapper(*args, **kwargs):
            key = f"{func.__name__}:{json.dumps(str(args + tuple(kwargs.values())))}"
            cached = await cache.get(key)
            if cached:
                return json.loads(cached)
            result = await func(*args, **kwargs)
            await cache.setex(key, ttl, json.dumps(result))
            return result
        return wrapper
    return decorator
```

### 2. Add Rate Limiting
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.post("/api/research")
@limiter.limit("5/minute")
async def start_research(request: Request, query: str):
    # ... implementation
```

### 3. Parallel Agent Execution
```python
import asyncio

async def process_query_parallel(self, query: str):
    """Run agents in parallel where possible"""
    
    # These can run in parallel
    news_task = asyncio.create_task(self.news_agent.process({"query": query}))
    weather_task = asyncio.create_task(self.weather_agent.process({"query": query}))
    research_task = asyncio.create_task(self.researcher.process({"query": query}))
    
    results = await asyncio.gather(
        news_task,
        weather_task,
        research_task,
        return_exceptions=True
    )
    
    return results
```

---

## 🔐 Security Checklist

- [ ] Use environment variables for all secrets
- [ ] Implement CORS properly (whitelist origins)
- [ ] Add request validation with Pydantic
- [ ] Use HTTPS in production
- [ ] Implement rate limiting
- [ ] Add authentication (JWT tokens)
- [ ] Validate file uploads
- [ ] Sanitize user inputs
- [ ] Add CSRF protection
- [ ] Use database connection pooling

---

## 📈 Deployment Checklist

- [ ] All environment variables configured
- [ ] Database migrations run
- [ ] Static files built (frontend)
- [ ] Logging configured
- [ ] Health checks passing
- [ ] API rate limiting enabled
- [ ] CORS configured
- [ ] Redis/Cache running
- [ ] Celery workers running
- [ ] SSL certificates installed

---

## 📞 Troubleshooting

### Backend Won't Start
```bash
# Check for port conflicts
lsof -i :8000

# Check logs
tail -f logs/research_ai.log

# Verify Python version
python --version  # Should be 3.10+
```

### API Returns 500 Error
1. Check backend logs
2. Verify database connection
3. Check API key validity
4. Verify environment variables loaded

### Frontend Can't Connect
1. Verify backend is running: `curl http://localhost:8000/api/health`
2. Check CORS settings in main.py
3. Check frontend API URL: should be `http://localhost:8000`

### Slow Responses
1. Check if using demo mode (simulated responses)
2. Monitor API rate limits
3. Check database query performance
4. Consider adding caching
