"""Coordinator Agent - Orchestrates all agents"""
from typing import Dict, Any, List, Optional
from datetime import datetime
import asyncio
import uuid
import logging

logger = logging.getLogger(__name__)


class Coordinator:
    """Orchestrates all agents and manages multi-agent workflow"""
    
    def __init__(self, planner_agent, research_agent, analyzer_agent,
                 writer_agent, reviewer_agent, llm_manager):
        self.planner = planner_agent
        self.researcher = research_agent
        self.analyzer = analyzer_agent
        self.writer = writer_agent
        self.reviewer = reviewer_agent
        self.llm_manager = llm_manager
        self.active_tasks: Dict[str, Dict] = {}
        self.task_history: List[Dict] = []
        
    async def process_query(self, query: str, context: Optional[Dict] = None) -> Dict[str, Any]:
        """Main orchestration method - coordinates all agents"""
        task_id = str(uuid.uuid4())[:8]
        start_time = datetime.now()
        
        logger.info(f"Coordinator: Processing query '{query[:50]}...' (Task: {task_id})")
        
        # Initialize task
        task = {
            "task_id": task_id,
            "query": query,
            "status": "processing",
            "current_agent": "planner",
            "progress": 0,
            "started_at": start_time.isoformat()
        }
        self.active_tasks[task_id] = task
        
        try:
            # PHASE 1: PLANNING
            task["current_agent"] = "planner"
            task["progress"] = 10
            logger.info(f"Phase 1: Planning for task {task_id}")
            
            plan_result = await self.planner.process({
                "query": query,
                "complexity": context.get("complexity", "medium") if context else "medium"
            })
            
            # PHASE 2: RESEARCH
            task["current_agent"] = "researcher"
            task["progress"] = 30
            logger.info(f"Phase 2: Research for task {task_id}")
            
            research_result = await self.researcher.process({
                "query": query,
                "context": context or {},
                "plan": plan_result.get("plan", {})
            })
            
            # PHASE 3: ANALYSIS
            task["current_agent"] = "analyzer"
            task["progress"] = 55
            logger.info(f"Phase 3: Analysis for task {task_id}")
            
            analysis_result = await self.analyzer.process({
                "query": query,
                "findings": research_result.get("findings", [])
            })
            
            # PHASE 4: WRITING
            task["current_agent"] = "writer"
            task["progress"] = 75
            logger.info(f"Phase 4: Writing for task {task_id}")
            
            writing_result = await self.writer.process({
                "query": query,
                "insights": analysis_result.get("key_insights", []),
                "entities": analysis_result.get("entities", {}),
                "citations": research_result.get("citations", []),
                "predictions": analysis_result.get("predictions", [])
            })
            
            # PHASE 5: REVIEW
            task["current_agent"] = "reviewer"
            task["progress"] = 90
            logger.info(f"Phase 5: Review for task {task_id}")
            
            review_result = await self.reviewer.process({
                "report": writing_result.get("report", {}),
                "findings": research_result.get("findings", [])
            })
            
            # COMPLETE
            end_time = datetime.now()
            execution_time = (end_time - start_time).total_seconds()
            
            final_response = {
                "task_id": task_id,
                "query": query,
                "status": "completed",
                "execution_time": execution_time,
                "agents_used": ["planner", "researcher", "analyzer", "writer", "reviewer"],
                "final_report": review_result.get("improved_report", writing_result.get("report", {})),
                "quality_score": review_result.get("quality_score", 0.85),
                "citations": research_result.get("citations", []),
                "key_insights": analysis_result.get("key_insights", []),
                "predictions": analysis_result.get("predictions", []),
                "completed_at": end_time.isoformat()
            }
            
            task.update({
                "status": "completed",
                "progress": 100,
                "current_agent": None,
                "result": final_response
            })
            
            self.task_history.append(final_response)
            logger.info(f"Task {task_id} completed in {execution_time:.2f}s")
            
            return final_response
            
        except Exception as e:
            logger.error(f"Task {task_id} failed: {str(e)}")
            task.update({
                "status": "failed",
                "error": str(e),
                "current_agent": None
            })
            
            return {
                "task_id": task_id,
                "query": query,
                "status": "failed",
                "error": str(e)
            }
    
    async def process_batch(self, queries: List[str]) -> List[Dict]:
        """Process multiple queries in parallel"""
        tasks = [self.process_query(query) for query in queries]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        processed = []
        for result in results:
            if isinstance(result, Exception):
                processed.append({"error": str(result)})
            else:
                processed.append(result)
        
        return processed
    
    def get_task_status(self, task_id: str) -> Optional[Dict]:
        """Get status of a specific task"""
        return self.active_tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Dict]:
        """Get all active tasks"""
        return list(self.active_tasks.values())
    
    def get_task_history(self, limit: int = 50) -> List[Dict]:
        """Get task history"""
        return self.task_history[-limit:]
    
    def cancel_task(self, task_id: str) -> bool:
        """Cancel a running task"""
        if task_id in self.active_tasks:
            self.active_tasks[task_id]["status"] = "cancelled"
            return True
        return False
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get coordinator metrics"""
        completed = [t for t in self.task_history if t.get("status") == "completed"]
        failed = [t for t in self.task_history if t.get("status") == "failed"]
        
        avg_quality = 0
        avg_time = 0
        
        if completed:
            avg_quality = sum(t.get("quality_score", 0) for t in completed) / len(completed)
            avg_time = sum(t.get("execution_time", 0) for t in completed) / len(completed)
        
        return {
            "total_tasks": len(self.task_history),
            "completed_tasks": len(completed),
            "failed_tasks": len(failed),
            "active_tasks": len([t for t in self.active_tasks.values() if t["status"] == "processing"]),
            "average_quality_score": avg_quality,
            "average_execution_time": avg_time
        }