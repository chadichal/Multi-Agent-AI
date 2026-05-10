from typing import Dict, Any, List, Optional
import hashlib
from datetime import datetime
import io
try:
    import PyPDF2
except ImportError:
    PyPDF2 = None

try:
    from docx import Document
except ImportError:
    Document = None
from ..utils.logger import get_logger

logger = get_logger("DocumentProcessor")

class DocumentProcessor:
    def __init__(self, chunk_size: int = 500):
        self.chunk_size = chunk_size
    
    async def process_document(self, file_content: bytes, filename: str) -> Dict[str, Any]:
        text = await self._extract_text(file_content, filename)
        
        doc_id = hashlib.md5(f"{filename}{datetime.now()}".encode()).hexdigest()
        
        return {
            "id": doc_id,
            "filename": filename,
            "text": text,
            "chunks": self._chunk_text(text),
            "word_count": len(text.split()),
            "processed_at": datetime.now().isoformat()
        }
    
    async def _extract_text(self, file_content: bytes, filename: str) -> str:
        if filename.endswith('.pdf'):
            return self._extract_pdf(file_content)
        elif filename.endswith('.docx'):
            return self._extract_docx(file_content)
        else:
            return file_content.decode('utf-8', errors='ignore')
    
    def _extract_pdf(self, content: bytes) -> str:
        if PyPDF2 is None:
            raise RuntimeError("PyPDF2 is not installed. Install it to process PDF files.")
        text = ""
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(content))
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    
    def _extract_docx(self, content: bytes) -> str:
        if Document is None:
            raise RuntimeError("python-docx is not installed. Install it to process DOCX files.")
        doc = Document(io.BytesIO(content))
        return "\n".join([para.text for para in doc.paragraphs])
    
    def _chunk_text(self, text: str) -> List[str]:
        words = text.split()
        chunks = []
        for i in range(0, len(words), self.chunk_size):
            chunk = " ".join(words[i:i+self.chunk_size])
            chunks.append(chunk)
        return chunks