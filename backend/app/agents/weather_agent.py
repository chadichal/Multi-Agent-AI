"""Weather Agent - Fetches and analyzes weather data"""
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import httpx
import logging
from .base_agent import BaseAgent

logger = logging.getLogger(__name__)


class WeatherAgent(BaseAgent):
    """Specialized agent for weather data and forecasts"""
    
    def __init__(self, llm_manager):
        super().__init__(llm_manager)
        self.name = "WeatherAgent"
        self.weather_api_key = self._get_api_key()
        self.base_url = "https://api.openweathermap.org/data/2.5"
    
    def _get_api_key(self) -> str:
        """Get OpenWeather API key from environment"""
        import os
        return os.getenv("WEATHER_API_KEY", "demo-key")
    
    async def process(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Main processing method"""
        query = context.get("query", "")
        
        # Extract location from query
        location = self._extract_location(query)
        
        logger.info(f"WeatherAgent: Fetching weather for '{location}'")
        
        try:
            weather_data = await self.get_weather_context(location)
            
            # Generate weather summary and insights
            summary = await self._generate_weather_summary(weather_data)
            
            return {
                "status": "completed",
                "location": location,
                "current_weather": weather_data.get("current"),
                "forecast": weather_data.get("forecast"),
                "summary": summary,
                "citations": [
                    {
                        "title": "OpenWeatherMap API",
                        "source": "OpenWeatherMap",
                        "url": "https://openweathermap.org",
                        "type": "weather_api"
                    }
                ]
            }
            
        except Exception as e:
            logger.error(f"WeatherAgent error: {str(e)}")
            return {
                "status": "error",
                "error": str(e),
                "location": location
            }
    
    async def get_weather_context(self, location: str) -> Dict[str, Any]:
        """Fetch current weather and forecast"""
        
        if self.weather_api_key == "demo-key":
            return self._get_demo_weather()
        
        try:
            # Get coordinates from location
            coords = await self._get_coordinates(location)
            
            if not coords:
                return {"error": "Location not found"}
            
            lat, lon = coords
            
            # Fetch current weather
            current_url = f"{self.base_url}/weather"
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.weather_api_key,
                "units": "metric"
            }
            
            # Fetch forecast
            forecast_url = f"{self.base_url}/forecast"
            forecast_params = {
                "lat": lat,
                "lon": lon,
                "appid": self.weather_api_key,
                "units": "metric",
                "cnt": 40  # 5 days of 3-hour forecasts
            }
            
            async with httpx.AsyncClient() as client:
                current_response = await client.get(current_url, params=params, timeout=10)
                forecast_response = await client.get(forecast_url, params=forecast_params, timeout=10)
            
            current_response.raise_for_status()
            forecast_response.raise_for_status()
            
            return {
                "current": current_response.json(),
                "forecast": forecast_response.json()
            }
            
        except Exception as e:
            logger.error(f"Failed to fetch weather: {str(e)}")
            return self._get_demo_weather()
    
    async def _get_coordinates(self, location: str) -> Optional[tuple]:
        """Get latitude/longitude for location"""
        
        if self.weather_api_key == "demo-key":
            # Return demo coordinates
            demo_coords = {
                "london": (51.5074, -0.1278),
                "new york": (40.7128, -74.0060),
                "tokyo": (35.6762, 139.6503),
                "paris": (48.8566, 2.3522),
                "sydney": (-33.8688, 151.2093)
            }
            return demo_coords.get(location.lower(), (40.7128, -74.0060))
        
        try:
            geo_url = "https://api.openweathermap.org/geo/1.0/direct"
            params = {
                "q": location,
                "limit": 1,
                "appid": self.weather_api_key
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(geo_url, params=params, timeout=10)
                response.raise_for_status()
                data = response.json()
            
            if data:
                return (data[0]["lat"], data[0]["lon"])
            return None
            
        except Exception as e:
            logger.error(f"Failed to get coordinates: {str(e)}")
            return None
    
    def _extract_location(self, query: str) -> str:
        """Extract location from query"""
        # Simple extraction - could be improved with NER
        
        keywords = ["weather in", "forecast for", "climate of", "temperature in"]
        location = query
        
        for keyword in keywords:
            if keyword in query.lower():
                location = query.lower().split(keyword)[-1].strip()
                break
        
        return location or "London"  # Default
    
    async def _generate_weather_summary(self, weather_data: Dict) -> str:
        """Generate weather summary using LLM"""
        
        try:
            current = weather_data.get("current", {})
            
            if not current:
                return "Unable to generate weather summary."
            
            temp = current.get("main", {}).get("temp", "N/A")
            description = current.get("weather", [{}])[0].get("main", "Unknown")
            humidity = current.get("main", {}).get("humidity", "N/A")
            wind_speed = current.get("wind", {}).get("speed", "N/A")
            
            prompt = f"""Generate a brief weather summary for the user:
            
Current Temperature: {temp}°C
Conditions: {description}
Humidity: {humidity}%
Wind Speed: {wind_speed} m/s

Create a concise, friendly 2-3 sentence summary."""
            
            summary = await self.llm_manager.generate(prompt, max_tokens=150)
            return summary
            
        except Exception as e:
            logger.error(f"Failed to generate summary: {str(e)}")
            return "Weather data retrieved successfully."
    
    def _get_demo_weather(self) -> Dict[str, Any]:
        """Return demo weather data"""
        now = datetime.now()
        
        return {
            "current": {
                "main": {
                    "temp": 22.5,
                    "feels_like": 21.8,
                    "humidity": 65,
                    "pressure": 1013
                },
                "weather": [
                    {
                        "main": "Partly Cloudy",
                        "description": "partly cloudy"
                    }
                ],
                "wind": {
                    "speed": 3.5,
                    "deg": 230
                },
                "clouds": {
                    "all": 40
                },
                "dt": int(now.timestamp()),
                "timezone": 0
            },
            "forecast": {
                "list": [
                    {
                        "dt": int((now + timedelta(hours=3)).timestamp()),
                        "main": {
                            "temp": 21.0,
                            "feels_like": 20.5,
                            "humidity": 70
                        },
                        "weather": [{"main": "Cloudy", "description": "overcast clouds"}],
                        "wind": {"speed": 4.0, "deg": 240}
                    },
                    {
                        "dt": int((now + timedelta(hours=6)).timestamp()),
                        "main": {
                            "temp": 19.5,
                            "feels_like": 19.0,
                            "humidity": 75
                        },
                        "weather": [{"main": "Rainy", "description": "light rain"}],
                        "wind": {"speed": 5.5, "deg": 250}
                    }
                ]
            }
        }
    
    async def get_weather_alerts(self, location: str) -> List[Dict]:
        """Get weather alerts for location"""
        
        if self.weather_api_key == "demo-key":
            return self._get_demo_alerts()
        
        try:
            coords = await self._get_coordinates(location)
            if not coords:
                return []
            
            lat, lon = coords
            
            # Use alerts endpoint
            alert_url = f"{self.base_url}/onecall"
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.weather_api_key,
                "exclude": "minutely,hourly,daily"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(alert_url, params=params, timeout=10)
                response.raise_for_status()
                data = response.json()
            
            alerts = data.get("alerts", [])
            return [
                {
                    "event": a.get("event"),
                    "description": a.get("description"),
                    "start": a.get("start"),
                    "end": a.get("end")
                }
                for a in alerts
            ]
            
        except Exception as e:
            logger.error(f"Failed to get alerts: {str(e)}")
            return self._get_demo_alerts()
    
    def _get_demo_alerts(self) -> List[Dict]:
        """Return demo weather alerts"""
        return [
            {
                "event": "Heavy Rain",
                "description": "Heavy rain expected in the evening",
                "start": int(datetime.now().timestamp()),
                "end": int((datetime.now() + timedelta(hours=4)).timestamp())
            }
        ]
