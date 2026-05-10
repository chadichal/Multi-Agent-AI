"""Planner Agent - Breaks down tasks into executable steps"""
from typing import Dict, Any, List
import json
from .base_agent import BaseAgent


class PlannerAgent(BaseAgent):
    """Agent responsible for creating execution plans"""
    
    def __init__(self, llm_manager):
        super().__init__("PlannerAgent", llm_manager)
        
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create execution plan from user query"""
        self.update_state("planning")
        
        query = input_data.get("query", "")
        complexity = input_data.get("complexity", "medium")
        
        # Create plan using LLM
        plan = await self._create_plan(query, complexity)
        
        # Add plan to memory
        self.add_to_memory({"query": query, "plan": plan})
        
        self.update_state("completed")
        
        return {
            "agent": self.name,
            "agent_id": self.agent_id,
            "status": "success",
            "plan": plan,
            "steps": len(plan),
            "estimated_time": sum(step.get("estimated_time", 5) for step in plan),
            "complexity": complexity
        }
    
    async def _create_plan(self, query: str, complexity: str) -> List[Dict]:
        """Generate execution plan using LLM"""
        
        plan_prompt = f"""
        Create a detailed research plan for: "{query}"
        Complexity: {complexity}
        
        Break down into these steps:
        1. Information retrieval (web search, document search)
        2. Data extraction and entity recognition
        3. Analysis and insight generation
        4. Report writing with citations
        5. Quality review and fact-checking
        
        Return as JSON array:
        [
            {{"step": 1, "agent": "researcher", "action": "Search for information", "estimated_time": 10}},
            {{"step": 2, "agent": "analyzer", "action": "Extract key insights", "estimated_time": 15}},
            {{"step": 3, "agent": "writer", "action": "Generate report", "estimated_time": 20}},
            {{"step": 4, "agent": "reviewer", "action": "Fact-check and improve", "estimated_time": 10}}
        ]
        """
        
        response = await self.llm_manager.generate(plan_prompt)
        
        try:
            # Try to parse JSON
            plan = json.loads(response)
            if isinstance(plan, dict):
                plan = plan.get("plan", [])
        except:
            # Default plan if parsing fails
            plan = [
                {
                    "step": 1,
                    "agent": "researcher",
                    "action": "Search and retrieve information",
                    "estimated_time": 10,
                    "description": f"Gather information about {query}"
                },
                {
                    "step": 2,
                    "agent": "analyzer",
                    "action": "Extract key insights and entities",
                    "estimated_time": 15,
                    "description": "Analyze research findings"
                },
                {
                    "step": 3,
                    "agent": "writer",
                    "action": "Generate comprehensive report",
                    "estimated_time": 20,
                    "description": "Write structured research report"
                },
                {
                    "step": 4,
                    "agent": "reviewer",
                    "action": "Review and improve quality",
                    "estimated_time": 10,
                    "description": "Fact-check and enhance report"
                }
            ]
        
        return plan