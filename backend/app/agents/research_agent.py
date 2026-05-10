"""Research Agent - Searches and retrieves information"""
from typing import Dict, Any, List
from pathlib import Path
import csv
import random
import urllib.parse
import urllib.request
import json
from .base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    """Agent responsible for information retrieval"""
    
    def __init__(self, llm_manager, vector_store, document_processor):
        super().__init__("ResearchAgent", llm_manager)
        self.vector_store = vector_store
        self.document_processor = document_processor
        self.dataset_rows = self._load_dataset_rows()
        
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Perform research based on plan"""
        self.update_state("researching")
        
        query = input_data.get("query", "")
        context = input_data.get("context", {})
        plan = input_data.get("plan", {})
        
        # Multi-source retrieval
        findings = await self._multi_source_retrieval(query, context)
        
        # Extract citations
        citations = self._extract_citations(findings)
        
        # Rank results by relevance
        ranked_findings = self._rank_results(findings, query)
        
        self.add_to_memory({"query": query, "findings": ranked_findings[:10]})
        
        self.update_state("completed")
        
        return {
            "agent": self.name,
            "agent_id": self.agent_id,
            "status": "success",
            "findings": ranked_findings[:10],
            "citations": citations,
            "total_sources": len(findings),
            "relevance_score": self._calculate_relevance(ranked_findings)
        }
    
    async def _multi_source_retrieval(self, query: str, context: Dict) -> List[Dict]:
        """Retrieve from multiple sources"""
        all_findings = []

        # Run retrieval sources in parallel for faster responses.
        web_results, academic_results, doc_results, dataset_results, live_results = await self._retrieve_sources(
            query, context
        )
        all_findings.extend(web_results)
        all_findings.extend(academic_results)
        all_findings.extend(doc_results)
        all_findings.extend(dataset_results)
        all_findings.extend(live_results)
        
        return all_findings

    async def _retrieve_sources(self, query: str, context: Dict):
        return await __import__("asyncio").gather(
            self._simulate_web_search(query),
            self._simulate_academic_search(query),
            self._simulate_document_search(query, context),
            self._search_dataset(query),
            self._live_web_search(query),
            return_exceptions=False
        )
    
    async def _simulate_web_search(self, query: str) -> List[Dict]:
        """Simulate web search - In production, integrate with actual APIs"""
        topics = query.lower().split()
        
        results = []
        sources = [
            {"title": f"Latest Research on {query}", "url": "https://example.com/1", "credibility": 0.85},
            {"title": f"Comprehensive Analysis of {query}", "url": "https://example.com/2", "credibility": 0.90},
            {"title": f"Expert Insights: {query}", "url": "https://example.com/3", "credibility": 0.88},
            {"title": f"Industry Report: {query} Trends", "url": "https://example.com/4", "credibility": 0.82},
            {"title": f"Case Studies on {query}", "url": "https://example.com/5", "credibility": 0.87}
        ]
        
        for i, source in enumerate(sources[:5], 1):
            results.append({
                "id": f"web_{i}",
                "source": "web",
                "title": source["title"],
                "url": source["url"],
                "content": f"This source provides detailed information about {query}. Key findings indicate significant impact and emerging trends. Research shows that {query} is transforming the industry with {random.randint(70, 98)}% adoption rate among leading organizations. Multiple case studies demonstrate positive outcomes and ROI improvements of up to {random.randint(30, 150)}%.",
                "relevance": source["credibility"],
                "credibility_score": source["credibility"],
                "date": "2024"
            })
        
        return results
    
    async def _simulate_academic_search(self, query: str) -> List[Dict]:
        """Simulate academic search"""
        results = []
        journals = [
            "Nature AI Journal",
            "IEEE Transactions",
            "ACM Computing Surveys",
            "Science Robotics",
            "Oxford Academic"
        ]
        
        for i, journal in enumerate(journals[:3], 1):
            results.append({
                "id": f"academic_{i}",
                "source": "academic",
                "title": f"Peer-Reviewed Study: {query}",
                "journal": journal,
                "doi": f"10.1000/xyz{i}",
                "content": f"Academic research on {query} reveals significant advancements. Studies indicate that implementation of AI solutions in this domain leads to efficiency gains of {random.randint(25, 85)}% and cost reduction of {random.randint(20, 60)}%. The research methodology included systematic review of {random.randint(50, 200)} studies and meta-analysis of key performance indicators.",
                "relevance": random.uniform(0.75, 0.95),
                "credibility_score": random.uniform(0.85, 0.98),
                "citation_count": random.randint(10, 500),
                "date": f"202{random.randint(0, 4)}"
            })
        
        return results
    
    async def _simulate_document_search(self, query: str, context: Dict) -> List[Dict]:
        """Simulate document search"""
        return []

    def _load_dataset_rows(self) -> List[Dict[str, str]]:
        """Load local CSV dataset for Kaggle-style structured retrieval."""
        data_path = Path(__file__).resolve().parents[2] / "data" / "kaggle_research_samples.csv"
        if not data_path.exists():
            return []

        rows: List[Dict[str, str]] = []
        try:
            with data_path.open("r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    rows.append(row)
        except Exception:
            return []
        return rows

    async def _search_dataset(self, query: str) -> List[Dict]:
        """Search local research dataset rows by keyword overlap."""
        if not self.dataset_rows:
            return []

        query_terms = set(query.lower().split())
        scored = []
        for row in self.dataset_rows:
            title = (row.get("title") or "").strip()
            summary = (row.get("summary") or "").strip()
            domain = (row.get("domain") or "").strip()
            url = (row.get("source_url") or "").strip()
            text = f"{title} {summary} {domain}".lower()
            overlap = sum(1 for t in query_terms if t in text)
            if overlap > 0:
                scored.append((overlap, row))

        scored.sort(key=lambda x: x[0], reverse=True)
        findings = []
        for idx, (_, row) in enumerate(scored[:5], 1):
            findings.append({
                "id": f"dataset_{idx}",
                "source": "dataset",
                "title": row.get("title", "Dataset finding"),
                "url": row.get("source_url", ""),
                "content": row.get("summary", ""),
                "domain": row.get("domain", ""),
                "relevance": 0.78,
                "credibility_score": 0.8,
                "date": row.get("year", "2024")
            })
        return findings

    async def _live_web_search(self, query: str) -> List[Dict]:
        """Fetch live summary data from Wikipedia API when available."""
        safe_query = query.strip().replace(" ", "_")
        if not safe_query:
            return []

        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{safe_query}"
        try:
            payload = await self._fetch_live_json(url)
            if not payload:
                return []
        except Exception:
            return []

        extract = (payload.get("extract") or "").strip()
        if not extract:
            return []

        return [{
            "id": "live_web_1",
            "source": "live_web",
            "title": payload.get("title", query),
            "url": payload.get("content_urls", {}).get("desktop", {}).get("page", ""),
            "content": extract,
            "relevance": 0.83,
            "credibility_score": 0.85,
            "date": "live"
        }]

    async def _fetch_live_json(self, url: str) -> Dict[str, Any]:
        """Fetch JSON from web using stdlib to avoid optional dependency failures."""
        try:
            from asyncio import to_thread

            def _request():
                req = urllib.request.Request(
                    url,
                    headers={
                        "User-Agent": "ResearchAI/1.0 (+https://localhost)"
                    },
                )
                with urllib.request.urlopen(req, timeout=6) as response:
                    if response.status != 200:
                        return {}
                    data = response.read().decode("utf-8", errors="ignore")
                    return json.loads(data)

            return await to_thread(_request)
        except Exception:
            return {}
    
    def _extract_citations(self, findings: List[Dict]) -> List[Dict]:
        """Extract and format citations"""
        citations = []
        for i, finding in enumerate(findings[:10], 1):
            citations.append({
                "id": f"cit_{i}",
                "title": finding.get("title", f"Source {i}"),
                "source": finding.get("source", "Unknown"),
                "url": finding.get("url", ""),
                "relevance": finding.get("relevance", 0.5),
                "credibility": finding.get("credibility_score", 0.5)
            })
        return citations
    
    def _rank_results(self, findings: List[Dict], query: str) -> List[Dict]:
        """Rank results by relevance and quality"""
        scored_findings = []
        query_terms = set(query.lower().split())
        
        for finding in findings:
            content_lower = finding.get("content", "").lower()
            term_matches = sum(1 for term in query_terms if term in content_lower)
            keyword_score = term_matches / len(query_terms) if query_terms else 0
            
            relevance = finding.get("relevance", 0.5)
            credibility = finding.get("credibility_score", 0.5)
            
            combined_score = (relevance * 0.4) + (credibility * 0.4) + (keyword_score * 0.2)
            finding["combined_score"] = combined_score
            scored_findings.append((combined_score, finding))
        
        scored_findings.sort(key=lambda x: x[0], reverse=True)
        return [finding for score, finding in scored_findings]
    
    def _calculate_relevance(self, findings: List[Dict]) -> float:
        """Calculate overall relevance score"""
        if not findings:
            return 0.0
        
        scores = [f.get("combined_score", 0.5) for f in findings[:5]]
        return sum(scores) / len(scores)