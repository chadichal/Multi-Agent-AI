"""Main FastAPI Application for Multi-Agent AI Research Assistant"""
from fastapi import FastAPI, HTTPException, BackgroundTasks, WebSocket, WebSocketDisconnect, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from typing import Optional, Dict, Any
from datetime import datetime
import asyncio
import json
import logging
import re
import os
from pydantic import BaseModel
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from .agents.coordinator import Coordinator
from .agents.planner_agent import PlannerAgent
from .agents.research_agent import ResearchAgent
from .agents.analyzer_agent import AnalyzerAgent
from .agents.writer_agent import WriterAgent
from .agents.reviewer_agent import ReviewerAgent
from .models.llm_manager import LLMManager
from .rag.vector_store import VectorStore
from .rag.document_processor import DocumentProcessor
from .utils.logger import get_logger

# Setup logging
logger = get_logger("Main")

# Initialize FastAPI app
app = FastAPI(
    title="Multi-Agent AI Research Assistant",
    description="Advanced AI-powered research system with multi-agent orchestration",
    version="2.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global components
llm_manager = None
vector_store = None
document_processor = None
coordinator = None
active_research = {}
websocket_connections = {}
interaction_log = []


class ChatRequest(BaseModel):
    query: str
    history: Optional[list] = None


def _log_interaction(interaction_type: str, query: str, response: Optional[str] = None) -> None:
    """Store recent user interactions for report/download context."""
    global interaction_log
    interaction_log.append({
        "type": interaction_type,
        "query": query,
        "response": response,
        "timestamp": datetime.now().isoformat()
    })
    if len(interaction_log) > 200:
        interaction_log = interaction_log[-200:]


def _build_interaction_markdown(task_query: str, related_logs: Optional[list] = None) -> str:
    """Create markdown section with chat + research user queries."""
    logs = related_logs or []
    lines = [
        "## User Requests and Chat History",
        "",
        f"- Research Query: {task_query}",
        ""
    ]
    if not logs:
        lines.append("- No prior chat requests were captured for this report.")
        return "\n".join(lines)

    lines.append("### Conversation Entries")
    lines.append("")
    for idx, item in enumerate(logs[-20:], 1):
        item_type = item.get("type", "chat").title()
        ts = item.get("timestamp", "")
        q = item.get("query", "")
        r = item.get("response", "")
        lines.append(f"{idx}. [{item_type}] {q}")
        if ts:
            lines.append(f"   - Time: {ts}")
        if r:
            lines.append(f"   - Assistant: {r[:280]}{'...' if len(r) > 280 else ''}")
    lines.append("")
    return "\n".join(lines)


def _enrich_report_with_interactions(task: Dict[str, Any]) -> Dict[str, Any]:
    """Return report payload enriched with interaction context."""
    report = task.get("final_report", {}) or {}
    base_content = report.get("content", "")
    task_query = task.get("query", "")
    related_logs = task.get("interaction_log", [])
    interaction_md = _build_interaction_markdown(task_query, related_logs)
    merged_content = f"{interaction_md}\n\n---\n\n{base_content}" if base_content else interaction_md

    enriched_report = dict(report)
    enriched_report["content"] = merged_content
    enriched_report["user_interactions"] = related_logs[-20:]
    enriched_report["research_query"] = task_query
    return enriched_report


def _markdown_to_plain_text(content: str) -> str:
    """Convert markdown text into cleaner plain-text for TXT downloads."""
    text = content or ""
    text = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
    text = re.sub(r'^\s{0,3}#{1,6}\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    text = re.sub(r'`([^`]*)`', r'\1', text)
    text = re.sub(r'^\s*[-*+]\s+', '- ', text, flags=re.MULTILINE)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

@app.on_event("startup")
async def startup_event():
    """Initialize components on startup with error handling"""
    global llm_manager, vector_store, document_processor, coordinator
    
    logger.info("=" * 80)
    logger.info("[START] Starting Multi-Agent AI Research Assistant...")
    logger.info("=" * 80)
    
    try:
        # Initialize LLM Manager
        logger.info("[INIT] Initializing LLM Manager...")
        llm_provider = os.getenv("LLM_PROVIDER", "openai")
        llm_model = os.getenv("LLM_MODEL", "gpt-4")
        llm_manager = LLMManager(model_type=llm_model)
        logger.info(f"[OK] LLM Manager initialized (Provider: {llm_provider})")
        
        # Initialize Vector Store
        logger.info("[INIT] Initializing Vector Store...")
        vector_store = VectorStore()
        logger.info("[OK] Vector Store initialized")
        
        # Initialize Document Processor
        logger.info("[INIT] Initializing Document Processor...")
        document_processor = DocumentProcessor()
        logger.info("[OK] Document Processor initialized")
        
        # Initialize Agents
        logger.info("[INIT] Initializing Research Agents...")
        planner = PlannerAgent(llm_manager)
        researcher = ResearchAgent(llm_manager, vector_store, document_processor)
        analyzer = AnalyzerAgent(llm_manager)
        writer = WriterAgent(llm_manager)
        reviewer = ReviewerAgent(llm_manager)
        logger.info("[OK] All research agents initialized")
        
        # Initialize Coordinator
        logger.info("[INIT] Initializing Coordinator...")
        coordinator = Coordinator(planner, researcher, analyzer, writer, reviewer, llm_manager)
        logger.info("[OK] Coordinator initialized")
        
        logger.info("=" * 80)
        logger.info("[OK] ALL COMPONENTS INITIALIZED SUCCESSFULLY!")
        logger.info("[OK] API is ready for requests on http://localhost:8000")
        logger.info("[OK] Health check: http://localhost:8000/api/health")
        logger.info("=" * 80)
        
    except Exception as e:
        logger.error("=" * 80)
        logger.error(f"❌ STARTUP FAILED: {str(e)}")
        logger.error("=" * 80)
        logger.error("Traceback:", exc_info=True)
        raise

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "Multi-Agent AI Research Assistant",
        "version": "2.0.0",
        "status": "operational",
        "endpoints": [
            "/api/research",
            "/api/research/{task_id}",
            "/api/upload",
            "/api/report/{task_id}/download",
            "/ws/{task_id}"
        ]
    }


@app.post("/api/research")
async def start_research(query: str, background_tasks: BackgroundTasks, 
                        complexity: str = "medium"):
    """Start a new research task"""
    global coordinator, active_research
    
    if not coordinator:
        raise HTTPException(status_code=500, detail="System not ready")
    
    try:
        _log_interaction("research", query)
        recent_logs = interaction_log[-20:]
        # Start coordinated research
        result = await coordinator.process_query(query, {"complexity": complexity})
        result["interaction_log"] = recent_logs
        
        # Store in active research
        task_id = result.get("task_id")
        active_research[task_id] = result
        
        return JSONResponse(content=result)
        
    except Exception as e:
        logger.error(f"Research error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/chat")
async def chat(request: ChatRequest):
    """Handle quick chatbot style responses"""
    global llm_manager

    if not llm_manager:
        logger.error("Chat requested but LLM manager not initialized")
        raise HTTPException(status_code=503, detail="System initializing, please try again")

    query = (request.query or "").strip()
    if not query:
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    try:
        logger.info(f"Chat query received: {query[:100]}...")
        history = request.history or []
        prompt = (
            "You are a helpful AI assistant for the Multi-Agent AI Research Assistant. "
            "Answer questions about:\n"
            "- Society and culture\n"
            "- Historical events and great leaders\n"
            "- Wars and conflicts\n"
            "- Economics and markets\n"
            "- Companies and business\n"
            "- Science and technology\n"
            "- Biology and nature\n"
            "- General knowledge\n\n"
            "Answer clearly and briefly, and include bullet points when useful.\n\n"
            f"User query: {query}"
        )
        response = await llm_manager.generate_with_context(prompt, history)
        _log_interaction("chat", query, response)
        
        logger.info(f"Chat response sent: {response[:100]}...")
        return JSONResponse(content={
            "status": "completed",
            "query": query,
            "response": response,
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        logger.error(f"Chat error: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/research/{task_id}")
async def get_research_status(task_id: str):
    """Get status of research task"""
    global coordinator, active_research
    
    # Check active tasks first
    if task_id in active_research:
        return JSONResponse(content=active_research[task_id])
    
    # Check coordinator
    task_status = coordinator.get_task_status(task_id) if coordinator else None
    if task_status:
        return JSONResponse(content=task_status)
    
    raise HTTPException(status_code=404, detail="Task not found")


@app.get("/api/research/{task_id}/report")
async def get_report(task_id: str, format: str = "json"):
    """Get research report"""
    global active_research
    
    if task_id not in active_research:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = active_research[task_id]
    
    if task.get("status") != "completed":
        raise HTTPException(status_code=400, detail="Research not completed")
    
    report = task.get("final_report", {})
    enriched_report = _enrich_report_with_interactions(task)
    
    if format == "json":
        return JSONResponse(content=enriched_report)
    elif format == "markdown":
        content = enriched_report.get("content", "")
        return StreamingResponse(
            iter([content]),
            media_type="text/markdown",
            headers={"Content-Disposition": f"attachment; filename=report_{task_id}.md"}
        )
    else:
        return JSONResponse(content=report)


@app.post("/api/upload")
async def upload_document(
    file: UploadFile = File(...)
):
    """Upload document for processing"""
    global document_processor
    
    if not document_processor:
        raise HTTPException(status_code=500, detail="Document processor not ready")
    
    try:
        # Read file content - this ensures we get bytes, not None
        file_content = await file.read()
        
        # Validate that content exists
        if not file_content:
            raise HTTPException(status_code=400, detail="Empty file uploaded")
        
        # Process the document with the bytes content
        processed = await document_processor.process_document(
            file_content=file_content, 
            filename=file.filename or "document"
        )
        
        return JSONResponse(content={
            "message": "Document uploaded successfully",
            "doc_id": processed.get("id"),
            "filename": file.filename,
            "chunks": processed.get("chunk_count", 0)
        })
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Upload error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/report/{task_id}/download")
async def download_report(task_id: str, format: str = "txt"):
    """Download research report as file"""
    global active_research
    
    if task_id not in active_research:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = active_research[task_id]
    
    if task.get("status") != "completed":
        raise HTTPException(status_code=400, detail="Research not completed")
    
    report = _enrich_report_with_interactions(task)
    content = report.get("content", "")
    
    # Set appropriate media type based on format
    media_type = "text/plain"
    extension = "txt"
    
    if format.lower() == "md" or format.lower() == "markdown":
        media_type = "text/markdown"
        extension = "md"
    elif format.lower() == "json":
        content = json.dumps(report, indent=2)
        media_type = "application/json"
        extension = "json"
    else:
        content = _markdown_to_plain_text(content)
    
    return StreamingResponse(
        iter([content.encode("utf-8")]),
        media_type=media_type,
        headers={"Content-Disposition": f"attachment; filename=research_report_{task_id}.{extension}"}
    )


@app.get("/api/metrics")
async def get_metrics():
    """Get system metrics"""
    global coordinator
    
    if coordinator:
        metrics = coordinator.get_metrics()
        return JSONResponse(content=metrics)
    
    return JSONResponse(content={"status": "metrics unavailable"})


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    status = {
        "status": "healthy" if coordinator else "degraded",
        "timestamp": datetime.now().isoformat(),
        "version": "2.0.0",
        "components": {
            "llm_manager": llm_manager is not None,
            "vector_store": vector_store is not None,
            "document_processor": document_processor is not None,
            "coordinator": coordinator is not None
        },
        "api_endpoints": {
            "health": "/api/health",
            "chat": "/api/chat",
            "research": "/api/research",
            "research_status": "/api/research/{task_id}",
            "report": "/api/report/{task_id}/download",
            "metrics": "/api/metrics"
        }
    }
    
    if coordinator:
        return JSONResponse(content=status)
    else:
        return JSONResponse(content=status, status_code=503)


@app.websocket("/ws/{task_id}")
async def websocket_endpoint(websocket: WebSocket, task_id: str):
    """WebSocket endpoint for real-time updates"""
    await websocket.accept()
    websocket_connections[task_id] = websocket
    
    try:
        while True:
            if task_id in active_research:
                task = active_research[task_id]
                await websocket.send_json({
                    "type": "status",
                    "task_id": task_id,
                    "status": task.get("status", "processing"),
                    "progress": task.get("progress", 0),
                    "current_agent": task.get("current_agent"),
                    "timestamp": datetime.now().isoformat()
                })
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        if task_id in websocket_connections:
            del websocket_connections[task_id]
    except Exception as e:
        logger.error(f"WebSocket error: {e}")