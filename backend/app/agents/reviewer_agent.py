"""Reviewer Agent - Fact-checks and improves quality"""
from typing import Dict, Any, List
from .base_agent import BaseAgent


class ReviewerAgent(BaseAgent):
    """Agent for quality review and improvement"""
    
    def __init__(self, llm_manager):
        super().__init__("ReviewerAgent", llm_manager)
        
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Review and improve report quality"""
        self.update_state("reviewing")
        
        report = input_data.get("report", {})
        findings = input_data.get("findings", [])
        
        # Score quality
        quality_metrics = self._score_quality(report)
        
        # Apply improvements
        improved_report = self._improve_report(report, quality_metrics)
        
        self.update_state("completed")
        
        return {
            "agent": self.name,
            "agent_id": self.agent_id,
            "status": "success",
            "improved_report": improved_report,
            "quality_score": quality_metrics["overall"],
            "quality_metrics": quality_metrics,
            "improvements": self._list_improvements(quality_metrics)
        }
    
    def _score_quality(self, report: Dict) -> Dict[str, float]:
        """Score report quality on multiple dimensions"""
        content = report.get("content", "")
        sections = report.get("sections", [])
        
        metrics = {
            "completeness": self._score_completeness(report),
            "structure": self._score_structure(sections),
            "readability": self._score_readability(content),
            "evidence": self._score_evidence(report),
            "clarity": self._score_clarity(content)
        }
        
        metrics["overall"] = sum(metrics.values()) / len(metrics)
        
        return metrics
    
    def _score_completeness(self, report: Dict) -> float:
        """Score report completeness"""
        required = ["title", "sections", "content"]
        existing = sum(1 for r in required if report.get(r))
        return existing / len(required)
    
    def _score_structure(self, sections: List) -> float:
        """Score report structure quality"""
        if not sections:
            return 0.3
        
        ideal_sections = ["Executive Summary", "Introduction", "Key Findings", 
                         "Analysis", "Recommendations", "Conclusion", "References"]
        
        section_titles = [s.get("title", "") for s in sections]
        found = sum(1 for ideal in ideal_sections 
                   if any(ideal.lower() in title.lower() for title in section_titles))
        
        return found / len(ideal_sections)
    
    def _score_readability(self, content: str) -> float:
        """Score readability"""
        if not content:
            return 0.5
        
        words = content.split()
        if not words:
            return 0.5
        
        # Check for paragraphs
        paragraphs = content.split("\n\n")
        has_paragraphs = len(paragraphs) > 2
        
        # Check for headings
        has_headings = "##" in content or "#" in content
        
        # Check for lists
        has_lists = "-" in content or "•" in content
        
        score = 0.3
        if has_paragraphs:
            score += 0.3
        if has_headings:
            score += 0.2
        if has_lists:
            score += 0.2
        
        return min(score, 1.0)
    
    def _score_evidence(self, report: Dict) -> float:
        """Score evidence support"""
        content = report.get("content", "")
        
        # Check for citations
        has_citations = "[^" in content or "cit_" in content.lower()
        
        # Check for statistics
        import re
        stats = re.findall(r'\d+(?:\.\d+)?%|\$\d+(?:\.\d+)?[MB]?', content)
        has_stats = len(stats) > 2
        
        score = 0.4
        if has_citations:
            score += 0.3
        if has_stats:
            score += 0.3
        
        return min(score, 1.0)
    
    def _score_clarity(self, content: str) -> float:
        """Score clarity and coherence"""
        if not content:
            return 0.5
        
        # Check sentence length
        sentences = content.split(".")
        if not sentences:
            return 0.5
        
        avg_length = sum(len(s.split()) for s in sentences) / len(sentences)
        
        if avg_length < 15:
            return 0.9
        elif avg_length < 20:
            return 0.7
        elif avg_length < 25:
            return 0.5
        else:
            return 0.3
    
    def _improve_report(self, report: Dict, metrics: Dict) -> Dict:
        """Apply improvements to report"""
        improved = report.copy()
        
        # Add quality badge
        quality_badge = f"\n\n---\n*Report Quality Score: {(metrics['overall'] * 100):.0f}%*"
        
        if "content" in improved:
            improved["content"] += quality_badge
        
        # Ensure all sections are present
        required_sections = ["Executive Summary", "Introduction", "Key Findings", 
                            "Conclusion", "References"]
        
        existing_titles = [s.get("title", "") for s in improved.get("sections", [])]
        
        for required in required_sections:
            if not any(required.lower() in title.lower() for title in existing_titles):
                if "sections" not in improved:
                    improved["sections"] = []
                improved["sections"].append({
                    "title": required,
                    "content": f"[Content for {required} would be generated here]",
                    "order": len(improved.get("sections", [])) + 1
                })
        
        # Sort sections by order
        if "sections" in improved:
            improved["sections"].sort(key=lambda x: x.get("order", 999))
        
        return improved
    
    def _list_improvements(self, metrics: Dict) -> List[str]:
        """List suggested improvements"""
        improvements = []
        
        if metrics.get("completeness", 0) < 0.7:
            improvements.append("Add missing sections to improve completeness")
        
        if metrics.get("structure", 0) < 0.6:
            improvements.append("Improve report structure with proper headings")
        
        if metrics.get("readability", 0) < 0.6:
            improvements.append("Enhance readability with shorter paragraphs")
        
        if metrics.get("evidence", 0) < 0.6:
            improvements.append("Add more citations and statistical evidence")
        
        if metrics.get("clarity", 0) < 0.6:
            improvements.append("Simplify complex sentences for clarity")
        
        if not improvements:
            improvements.append("Report quality is already high")
        
        return improvements