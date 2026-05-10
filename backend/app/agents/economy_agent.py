"""Economy Agent - Fetches and analyzes market and economic data"""
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import httpx
import logging
from .base_agent import BaseAgent

logger = logging.getLogger(__name__)


class EconomyAgent(BaseAgent):
    """Specialized agent for market and economic data"""
    
    def __init__(self, llm_manager):
        super().__init__(llm_manager)
        self.name = "EconomyAgent"
    
    async def process(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Main processing method"""
        query = context.get("query", "")
        
        # Extract ticker/indicator from query
        ticker = self._extract_ticker(query)
        
        logger.info(f"EconomyAgent: Fetching data for '{ticker}'")
        
        try:
            market_data = await self.get_market_data(ticker)
            
            # Generate analysis
            analysis = await self._generate_market_analysis(market_data, ticker)
            
            return {
                "status": "completed",
                "ticker": ticker,
                "market_data": market_data,
                "analysis": analysis,
                "citations": [
                    {
                        "title": "Yahoo Finance API",
                        "source": "Yahoo Finance",
                        "url": "https://finance.yahoo.com",
                        "type": "market_data"
                    }
                ]
            }
            
        except Exception as e:
            logger.error(f"EconomyAgent error: {str(e)}")
            return {
                "status": "error",
                "error": str(e),
                "ticker": ticker
            }
    
    async def get_market_data(self, ticker: str) -> Dict[str, Any]:
        """Fetch market data for ticker"""
        
        try:
            import yfinance as yf
            
            # Create ticker object
            stock = yf.Ticker(ticker)
            
            # Get historical data
            history = stock.history(period="1y")
            
            # Get current info
            info = stock.info if hasattr(stock, 'info') else {}
            
            # Get recommendations
            recommendations = stock.recommendations if hasattr(stock, 'recommendations') else None
            
            return {
                "ticker": ticker,
                "current_price": info.get("currentPrice", "N/A"),
                "previous_close": info.get("previousClose", "N/A"),
                "market_cap": info.get("marketCap", "N/A"),
                "pe_ratio": info.get("trailingPE", "N/A"),
                "dividend_yield": info.get("dividendYield", "N/A"),
                "52_week_high": info.get("fiftyTwoWeekHigh", "N/A"),
                "52_week_low": info.get("fiftyTwoWeekLow", "N/A"),
                "history": history.to_dict() if not history.empty else {},
                "recommendations": recommendations.to_dict() if recommendations is not None else {}
            }
            
        except ImportError:
            logger.warning("yfinance not installed, using demo data")
            return self._get_demo_market_data(ticker)
        except Exception as e:
            logger.error(f"Failed to fetch market data: {str(e)}")
            return self._get_demo_market_data(ticker)
    
    def _extract_ticker(self, query: str) -> str:
        """Extract stock ticker from query"""
        
        # Look for $ symbol or common tickers
        import re
        
        # Check for $ symbol
        match = re.search(r'\$([A-Z]+)', query.upper())
        if match:
            return match.group(1)
        
        # Check for common patterns
        keywords = ["stock of", "price of", "ticker", "trading"]
        for keyword in keywords:
            if keyword in query.lower():
                parts = query.lower().split(keyword)
                if len(parts) > 1:
                    ticker = parts[-1].strip().split()[0].upper()
                    if len(ticker) <= 5 and ticker.isalpha():
                        return ticker
        
        # Default
        return "AAPL"  # Apple as default
    
    async def _generate_market_analysis(self, market_data: Dict, ticker: str) -> str:
        """Generate market analysis using LLM"""
        
        try:
            current_price = market_data.get("current_price", "N/A")
            previous_close = market_data.get("previous_close", "N/A")
            pe_ratio = market_data.get("pe_ratio", "N/A")
            market_cap = market_data.get("market_cap", "N/A")
            
            prompt = f"""Provide a brief market analysis for {ticker}:

Current Price: ${current_price}
Previous Close: ${previous_close}
P/E Ratio: {pe_ratio}
Market Cap: ${market_cap}

Generate a 2-3 sentence analysis covering price trends, valuation, and outlook."""
            
            analysis = await self.llm_manager.generate(prompt, max_tokens=200)
            return analysis
            
        except Exception as e:
            logger.error(f"Failed to generate analysis: {str(e)}")
            return "Market data retrieved successfully."
    
    def _get_demo_market_data(self, ticker: str) -> Dict[str, Any]:
        """Return demo market data"""
        
        # Simulate realistic market data
        base_prices = {
            "AAPL": 195.50,
            "MSFT": 375.20,
            "GOOGL": 140.80,
            "TSLA": 250.00,
            "AMZN": 175.50
        }
        
        current_price = base_prices.get(ticker, 150.00)
        previous_close = current_price * 0.99
        
        return {
            "ticker": ticker,
            "current_price": round(current_price, 2),
            "previous_close": round(previous_close, 2),
            "market_cap": "2.8T",
            "pe_ratio": 28.5,
            "dividend_yield": 0.42,
            "52_week_high": round(current_price * 1.15, 2),
            "52_week_low": round(current_price * 0.85, 2),
            "history": {
                "Close": {
                    "demo": current_price
                }
            },
            "recommendations": {
                "buy": 25,
                "hold": 15,
                "sell": 5
            }
        }
    
    async def get_economic_indicators(self) -> Dict[str, Any]:
        """Fetch global economic indicators"""
        
        # This would typically use APIs like:
        # - World Bank API
        # - FRED (Federal Reserve Economic Data)
        # - Trading Economics API
        
        return self._get_demo_economic_indicators()
    
    def _get_demo_economic_indicators(self) -> Dict[str, Any]:
        """Return demo economic indicators"""
        
        return {
            "us_gdp_growth": 2.5,
            "us_inflation": 3.2,
            "us_unemployment": 3.8,
            "fed_rate": 5.25,
            "oil_price": 85.50,
            "gold_price": 2050.00,
            "bitcoin_price": 42500.00,
            "vix_index": 14.5,
            "yield_10y": 4.2,
            "dxydollar_index": 103.5,
            "timestamp": datetime.now().isoformat()
        }
    
    async def compare_stocks(self, tickers: List[str]) -> Dict[str, Any]:
        """Compare multiple stocks"""
        
        comparisons = {}
        
        for ticker in tickers:
            data = await self.get_market_data(ticker)
            comparisons[ticker] = {
                "price": data.get("current_price"),
                "pe_ratio": data.get("pe_ratio"),
                "market_cap": data.get("market_cap"),
                "dividend_yield": data.get("dividend_yield")
            }
        
        return {
            "comparison": comparisons,
            "timestamp": datetime.now().isoformat()
        }
    
    async def get_sector_performance(self) -> Dict[str, Any]:
        """Get market sector performance"""
        
        return self._get_demo_sector_performance()
    
    def _get_demo_sector_performance(self) -> Dict[str, Any]:
        """Return demo sector performance"""
        
        return {
            "sectors": {
                "Technology": 5.2,
                "Healthcare": 3.1,
                "Finance": 2.8,
                "Energy": -1.5,
                "Consumer": 1.2,
                "Industrials": 0.8,
                "Materials": -0.5,
                "Real Estate": 1.5,
                "Communications": 2.3,
                "Utilities": -0.2
            },
            "timestamp": datetime.now().isoformat(),
            "period": "1_month_ytd"
        }
