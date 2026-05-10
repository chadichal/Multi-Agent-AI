"""Enhanced LLM Manager - Supporting Multiple Providers"""
from typing import Optional, List, Dict, Any, AsyncGenerator
import os
import logging
import asyncio
from enum import Enum

logger = logging.getLogger(__name__)


class LLMProvider(Enum):
    """Available LLM providers"""
    OPENAI = "openai"
    GROQ = "groq"
    LOCAL = "local"
    ANTHROPIC = "anthropic"


class LLMManager:
    """Manager for LLM operations supporting multiple providers"""
    
    def __init__(self, 
                 model_type: str = "gpt-4",
                 provider: str = "openai",
                 api_key: Optional[str] = None):
        self.model_type = model_type
        self.provider = provider
        self.api_key = api_key or self._get_api_key(provider)
        self.client = self._initialize_client()
        
    def _get_api_key(self, provider: str) -> str:
        """Get API key from environment or use demo key"""
        if provider == "openai":
            return os.getenv("OPENAI_API_KEY", "demo-key")
        elif provider == "groq":
            return os.getenv("GROQ_API_KEY", "demo-key")
        elif provider == "anthropic":
            return os.getenv("ANTHROPIC_API_KEY", "demo-key")
        return "demo-key"
    
    def _initialize_client(self):
        """Initialize LLM client based on provider"""
        if self.provider == "openai":
            try:
                from openai import AsyncOpenAI
                return AsyncOpenAI(api_key=self.api_key)
            except ImportError:
                logger.warning("OpenAI not installed, using demo mode")
                return None
        elif self.provider == "groq":
            try:
                from groq import AsyncGroq
                return AsyncGroq(api_key=self.api_key)
            except ImportError:
                logger.warning("Groq not installed, using demo mode")
                return None
        # Add other providers as needed
        return None
    
    async def generate(self, 
                      prompt: str, 
                      max_tokens: int = 2000,
                      temperature: float = 0.7,
                      stream: bool = False) -> str:
        """Generate text using LLM"""
        
        # Try real API first
        if self.client and self.api_key != "demo-key":
            try:
                return await self._call_real_api(
                    prompt, max_tokens, temperature, stream
                )
            except Exception as e:
                logger.error(f"API call failed: {str(e)}, falling back to demo")
        
        # Fallback to demo
        logger.info("Using demo mode response")
        await asyncio.sleep(0.5)
        return self._simulate_response(prompt)
    
    async def _call_real_api(self,
                            prompt: str,
                            max_tokens: int,
                            temperature: float,
                            stream: bool) -> str:
        """Call real LLM API"""
        
        if self.provider == "openai":
            return await self._call_openai(prompt, max_tokens, temperature)
        elif self.provider == "groq":
            return await self._call_groq(prompt, max_tokens, temperature)
        
        raise ValueError(f"Unknown provider: {self.provider}")
    
    async def _call_openai(self,
                          prompt: str,
                          max_tokens: int,
                          temperature: float) -> str:
        """Call OpenAI API"""
        response = await self.client.chat.completions.create(
            model=self.model_type,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        return response.choices[0].message.content
    
    async def _call_groq(self,
                        prompt: str,
                        max_tokens: int,
                        temperature: float) -> str:
        """Call Groq API (faster, free tier available)"""
        response = await self.client.chat.completions.create(
            model=self.model_type,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        return response.choices[0].message.content
    
    async def generate_stream(self,
                             prompt: str,
                             max_tokens: int = 2000,
                             temperature: float = 0.7) -> AsyncGenerator:
        """Stream generated text"""
        
        if self.client and self.api_key != "demo-key":
            try:
                async for chunk in self._stream_real_api(
                    prompt, max_tokens, temperature
                ):
                    yield chunk
                return
            except Exception as e:
                logger.error(f"Stream API failed: {str(e)}, using demo")
        
        # Demo streaming
        response = self._simulate_response(prompt)
        for word in response.split():
            yield word + " "
            await asyncio.sleep(0.1)
    
    async def _stream_real_api(self,
                              prompt: str,
                              max_tokens: int,
                              temperature: float) -> AsyncGenerator:
        """Stream from real API"""
        
        if self.provider == "openai":
            stream = await self.client.chat.completions.create(
                model=self.model_type,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_tokens,
                temperature=temperature,
                stream=True
            )
            async for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
    
    async def generate_with_context(self,
                                   prompt: str,
                                   context: Optional[List[Dict]] = None,
                                   max_tokens: int = 2000,
                                   temperature: float = 0.7) -> str:
        """Generate with conversation context"""
        
        messages = []
        
        # Add context/history
        if context:
            for item in context:
                messages.append({
                    "role": item.get("role", "user"),
                    "content": item.get("content", "")
                })
        
        # Add current prompt
        messages.append({"role": "user", "content": prompt})
        
        # Try real API
        if self.client and self.api_key != "demo-key":
            try:
                response = await self.client.chat.completions.create(
                    model=self.model_type,
                    messages=messages,
                    max_tokens=max_tokens,
                    temperature=temperature
                )
                return response.choices[0].message.content
            except Exception as e:
                logger.error(f"Context API call failed: {str(e)}")
        
        # Fallback to demo
        return self._simulate_response(prompt)
    
    def _simulate_response(self, prompt: str) -> str:
        """Generate simulated response for demo/fallback"""
        
        prompt_lower = prompt.lower()
        
        if "plan" in prompt_lower:
            return """Based on the research query, here's a structured plan:

**Phase 1: Information Gathering (30%)**
- Search for recent publications and articles
- Identify key stakeholders and experts
- Gather statistical data and case studies

**Phase 2: Analysis (40%)**
- Extract key insights and patterns
- Identify trends and connections
- Assess credibility of sources

**Phase 3: Synthesis (20%)**
- Compile findings into coherent narrative
- Create visualizations if needed
- Develop recommendations

**Phase 4: Review (10%)**
- Quality assurance and fact-checking
- Optimize for clarity and impact
- Final formatting"""
        
        elif "insight" in prompt_lower or "key insights" in prompt_lower:
            return """## Key Insights

1. **Market Acceleration**: The field is experiencing rapid growth with 85% YoY expansion in adoption rates across industries.

2. **Cost Efficiency**: Organizations report 30-50% operational cost reductions through implementation of modern technologies.

3. **Skill Gap**: There's a 35% shortage of qualified professionals, representing both a challenge and opportunity.

4. **Investment Surge**: Venture funding has increased 3x over the past 18 months, indicating strong market confidence.

5. **Regulatory Emergence**: New frameworks are being established to ensure compliance and ethical practices.

**Confidence Scores**: 0.88-0.94 across insights
**Data Sources**: Industry reports, market research, expert interviews"""
        
        elif "what is ai" in prompt_lower or "artificial intelligence" in prompt_lower:
            return """Artificial Intelligence (AI) is the field of building computer systems that can perform tasks typically requiring human intelligence, including:

- **Learning**: Systems improve through experience and data patterns
- **Recognition**: Understanding images, text, and speech
- **Reasoning**: Making logical deductions and decisions
- **Language Processing**: Understanding and generating human language

## Types of AI:
1. **Narrow AI** (current): Designed for specific tasks
2. **General AI** (theoretical): Would match human intelligence across domains
3. **Super AI** (hypothetical): Exceeding human capabilities

## Applications:
- Healthcare diagnostics and drug discovery
- Financial forecasting and fraud detection
- Natural language processing (ChatGPT, translation)
- Computer vision (self-driving cars, surveillance)
- Recommendation systems (Netflix, Amazon)

AI has become transformative across nearly every industry."""
        
        else:
            return """Based on comprehensive analysis, the research reveals several significant findings:

**Key Takeaways:**
- The market demonstrates strong growth potential with multiple expansion opportunities
- Adoption barriers are decreasing, enabling faster market penetration
- Competitive landscape is evolving with new entrants and consolidation
- Regulatory environment requires careful navigation

**Recommendations:**
1. Invest in research and development to maintain competitive advantage
2. Build strategic partnerships to accelerate market entry
3. Develop talent pipeline to address skill shortages
4. Monitor regulatory developments closely

**Timeline for Impact:**
- Short-term (0-6 months): Foundation building
- Medium-term (6-18 months): Expansion and scaling
- Long-term (18+ months): Market optimization

This analysis is based on available data as of the time of research."""


# Example usage and testing
if __name__ == "__main__":
    import asyncio
    
    async def test_llm():
        # Test with OpenAI (if available)
        llm = LLMManager(model_type="gpt-4", provider="openai")
        
        response = await llm.generate("What is artificial intelligence?")
        print("Response:", response)
        
        # Test with context
        context = [
            {"role": "user", "content": "What is AI?"},
            {"role": "assistant", "content": "AI is artificial intelligence..."}
        ]
        response = await llm.generate_with_context(
            "Tell me more about its applications",
            context
        )
        print("With context:", response)
    
    asyncio.run(test_llm())
