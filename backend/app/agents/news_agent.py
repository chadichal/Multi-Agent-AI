"""News Agent - Fetches and analyzes current news data"""
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import httpx
import logging
from .base_agent import BaseAgent

logger = logging.getLogger(__name__)


class NewsAgent(BaseAgent):
    """Specialized agent for fetching and analyzing news data"""
    
    def __init__(self, llm_manager):
        super().__init__(llm_manager)
        self.name = "NewsAgent"
        self.news_api_key = self._get_api_key()
        self.base_url = "https://newsapi.org/v2"
    
    def _get_api_key(self) -> str:
        """Get NewsAPI key from environment"""
        import os
        return os.getenv("NEWS_API_KEY", "demo-key")
    
    async def process(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Main processing method - fetches and analyzes news"""
        query = context.get("query", "")
        days_back = context.get("days_back", 7)
        
        logger.info(f"NewsAgent: Fetching news for '{query}'")
        
        try:
            # Fetch articles
            articles = await self.fetch_news(query, days_back)
            
            if not articles:
                return {
                    "status": "no_results",
                    "message": "No news found for this topic",
                    "sources": [],
                    "summary": "Unable to find relevant news articles."
                }
            
            # Summarize and extract insights
            summary = await self._summarize_articles(articles)
            entities = self._extract_entities(articles)
            
            return {
                "status": "completed",
                "article_count": len(articles),
                "articles": articles[:10],  # Top 10
                "summary": summary,
                "entities": entities,
                "citations": [self._format_citation(a) for a in articles],
                "sources": [a["source"]["name"] for a in articles],
                "date_range": {
                    "start": articles[-1].get("publishedAt", ""),
                    "end": articles[0].get("publishedAt", "")
                }
            }
            
        except Exception as e:
            logger.error(f"NewsAgent error: {str(e)}")
            return {
                "status": "error",
                "error": str(e),
                "articles": [],
                "citations": []
            }
    
    async def fetch_news(self, query: str, days_back: int = 7) -> List[Dict]:
        """Fetch news articles from NewsAPI"""
        
        if self.news_api_key == "demo-key":
            return self._get_demo_news(query)
        
        try:
            query_date = (datetime.now() - timedelta(days=days_back)).isoformat()
            
            url = f"{self.base_url}/everything"
            params = {
                "q": query,
                "from": query_date,
                "sortBy": "publishedAt",
                "language": "en",
                "apiKey": self.news_api_key,
                "pageSize": 50
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params, timeout=10)
                response.raise_for_status()
                data = response.json()
            
            articles = data.get("articles", [])
            logger.info(f"Fetched {len(articles)} articles for query: {query}")
            return articles
            
        except Exception as e:
            logger.error(f"Failed to fetch news: {str(e)}, using demo data")
            return self._get_demo_news(query)
    
    def _get_demo_news(self, query: str) -> List[Dict]:
        """Return demo news articles for demo mode"""
        now = datetime.now()
        
        demo_articles = [
            {
                "source": {"id": "demo", "name": "Demo News Source"},
                "author": "Demo Author",
                "title": f"Latest developments in {query}",
                "description": f"This is a demo article about {query}. In production, this would fetch real news from NewsAPI.",
                "url": "https://example.com/demo",
                "urlToImage": "https://via.placeholder.com/800x600",
                "publishedAt": (now - timedelta(hours=2)).isoformat(),
                "content": f"Demo content about {query}. Real implementation would include actual article content."
            },
            {
                "source": {"id": "demo2", "name": "Another News Source"},
                "author": "Another Author",
                "title": f"Analysis: {query} trends continue",
                "description": f"An analysis piece on current {query} trends.",
                "url": "https://example.com/demo2",
                "urlToImage": "https://via.placeholder.com/800x600",
                "publishedAt": (now - timedelta(hours=4)).isoformat(),
                "content": f"Analysis content about {query}."
            },
            {
                "source": {"id": "demo3", "name": "Tech Insights"},
                "author": "Tech Reporter",
                "title": f"Expert interview: Future of {query}",
                "description": f"Industry experts discuss the future implications of {query}.",
                "url": "https://example.com/demo3",
                "urlToImage": "https://via.placeholder.com/800x600",
                "publishedAt": (now - timedelta(hours=6)).isoformat(),
                "content": f"Interview about {query} with industry experts."
            }
        ]
        
        return demo_articles
    
    async def _summarize_articles(self, articles: List[Dict]) -> str:
        """Summarize articles using LLM"""
        
        if not articles:
            return "No articles to summarize."
        
        # Combine article titles and descriptions
        article_texts = "\n\n".join([
            f"Title: {a.get('title', '')}\nDescription: {a.get('description', '')}"
            for a in articles[:5]
        ])
        
        prompt = f"""Summarize the following news articles in 2-3 sentences, highlighting the key trends and insights:

{article_texts}

Provide a concise, informative summary that captures the main points."""
        
        summary = await self.llm_manager.generate(prompt, max_tokens=300)
        return summary
    
    def _extract_entities(self, articles: List[Dict]) -> Dict[str, List[str]]:
        """Extract entities from articles"""
        # This is a simplified version - could use NER models for production
        entities = {
            "sources": [],
            "topics": [],
            "keywords": []
        }
        
        for article in articles[:5]:
            source = article.get("source", {}).get("name")
            if source:
                entities["sources"].append(source)
        
        # Remove duplicates
        entities["sources"] = list(set(entities["sources"]))
        
        return entities
    
    def _format_citation(self, article: Dict) -> Dict[str, Any]:
        """Format article as citation"""
        return {
            "title": article.get("title", ""),
            "source": article.get("source", {}).get("name", "Unknown"),
            "author": article.get("author", ""),
            "url": article.get("url", ""),
            "published_at": article.get("publishedAt", ""),
            "image": article.get("urlToImage", ""),
            "type": "news_article",
            "confidence": 0.9
        }
    
    async def get_trending_topics(self, region: str = "us") -> Dict[str, Any]:
        """Get trending topics for a region"""
        
        if self.news_api_key == "demo-key":
            return self._get_demo_trending()
        
        try:
            # Use top-headlines endpoint to find trending topics
            url = f"{self.base_url}/top-headlines"
            params = {
                "country": region,
                "pageSize": 20,
                "apiKey": self.news_api_key
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params, timeout=10)
                response.raise_for_status()
                data = response.json()
            
            articles = data.get("articles", [])
            
            # Extract trending topics from titles
            topics = {}
            for article in articles:
                title = article.get("title", "").lower()
                # Simple keyword extraction
                words = title.split()
                for word in words:
                    if len(word) > 5:  # Filter short words
                        topics[word] = topics.get(word, 0) + 1
            
            # Sort by frequency
            trending = sorted(topics.items(), key=lambda x: x[1], reverse=True)[:10]
            
            return {
                "region": region,
                "trending_topics": [t[0] for t in trending],
                "article_count": len(articles)
            }
            
        except Exception as e:
            logger.error(f"Failed to get trending topics: {str(e)}")
            return self._get_demo_trending()
    
    def _get_demo_trending(self) -> Dict[str, Any]:
        """Return demo trending topics"""
        return {
            "region": "global",
            "trending_topics": [
                "artificial intelligence",
                "technology",
                "climate",
                "politics",
                "economy",
                "science",
                "business",
                "health",
                "energy",
                "innovation"
            ],
            "article_count": 20
        }
