import numpy as np
from typing import List, Union
import hashlib
from sentence_transformers import SentenceTransformer
from ..utils.logger import get_logger

logger = get_logger("EmbeddingManager")

class EmbeddingManager:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.cache = {}
    
    async def encode(self, texts: Union[str, List[str]], normalize: bool = True) -> np.ndarray:
        if isinstance(texts, str):
            texts = [texts]
        
        embeddings = []
        uncached = []
        
        for text in texts:
            key = hashlib.md5(text.encode()).hexdigest()
            if key in self.cache:
                embeddings.append(self.cache[key])
            else:
                uncached.append(text)
        
        if uncached:
            new_embeddings = self.model.encode(uncached, normalize_embeddings=normalize)
            for text, emb in zip(uncached, new_embeddings):
                key = hashlib.md5(text.encode()).hexdigest()
                self.cache[key] = emb
                embeddings.append(emb)
        
        return np.array(embeddings)
    
    def get_dimension(self) -> int:
        return self.model.get_sentence_embedding_dimension()