"""Base Agent Class for Multi-Agent System"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from datetime import datetime
import asyncio
import uuid
import logging

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """Base class for all AI agents"""
    
    def __init__(self, name: str, llm_manager: Any):
        self.name = name
        self.llm_manager = llm_manager
        self.agent_id = str(uuid.uuid4())[:8]
        self.state = "idle"
        self.memory: List[Dict] = []
        self.created_at = datetime.now()
        self.task_count = 0
        
    @abstractmethod
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Main processing method for the agent"""
        pass
    
    async def initialize(self) -> None:
        """Initialize agent resources"""
        self.state = "initialized"
        logger.info(f"Agent {self.name} ({self.agent_id}) initialized")
        
    async def shutdown(self) -> None:
        """Cleanup agent resources"""
        self.state = "shutdown"
        logger.info(f"Agent {self.name} ({self.agent_id}) shutdown")
    
    def update_state(self, new_state: str) -> None:
        """Update agent state"""
        self.state = new_state
        logger.debug(f"Agent {self.name} state changed to {new_state}")
    
    def add_to_memory(self, item: Dict[str, Any]) -> None:
        """Add item to agent memory"""
        self.memory.append({
            "timestamp": datetime.now().isoformat(),
            "content": item
        })
        
        # Keep memory size manageable
        if len(self.memory) > 100:
            self.memory = self.memory[-50:]
    
    def get_memory(self, limit: int = 10) -> List[Dict]:
        """Retrieve recent memory items"""
        return self.memory[-limit:]
    
    def clear_memory(self) -> None:
        """Clear agent memory"""
        self.memory = []
    
    def get_status(self) -> Dict[str, Any]:
        """Get agent status"""
        return {
            "name": self.name,
            "agent_id": self.agent_id,
            "state": self.state,
            "task_count": self.task_count,
            "created_at": self.created_at.isoformat(),
            "memory_size": len(self.memory)
        }
    
    async def think(self, prompt: str, context: Optional[Dict] = None) -> str:
        """Agent reasoning using LLM"""
        self.task_count += 1
        full_prompt = f"You are {self.name}. {prompt}"
        
        if context:
            full_prompt += f"\n\nContext: {context}"
        
        response = await self.llm_manager.generate(full_prompt)
        return response
    
    async def validate_output(self, output: Dict[str, Any]) -> bool:
        """Validate agent output"""
        required_fields = ["agent", "status"]
        return all(field in output for field in required_fields)