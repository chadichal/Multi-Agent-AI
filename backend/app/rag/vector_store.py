import numpy as np
from typing import List, Dict, Any, Optional
import json
from pathlib import Path
from ..utils.logger import get_logger

logger = get_logger("VectorStore")

class VectorStore:
    def __init__(self, dimension: int = 384, persist_dir: str = "./data/vectors"):
        self.dimension = dimension
        self.persist_dir = Path(persist_dir)
        self.persist_dir.mkdir(parents=True, exist_ok=True)
        self.vectors = []
        self.metadata = []
        
    async def add_vectors(self, vectors: np.ndarray, metadata: List[Dict]):
        self.vectors.extend(vectors.tolist())
        self.metadata.extend(metadata)
        await self._persist()
        
    async def similarity_search(self, query_vector: np.ndarray, top_k: int = 10) -> List[Dict]:
        if not self.vectors:
            return []
        
        similarities = []
        for vec in self.vectors:
            sim = np.dot(query_vector, vec) / (np.linalg.norm(query_vector) * np.linalg.norm(vec))
            similarities.append(float(sim))
        
        indices = np.argsort(similarities)[-top_k:][::-1]
        
        return [{"similarity": similarities[i], "metadata": self.metadata[i]} for i in indices]
    
    async def _persist(self):
        data = {"vectors": self.vectors, "metadata": self.metadata}
        with open(self.persist_dir / "vectors.json", "w") as f:
            json.dump(data, f)