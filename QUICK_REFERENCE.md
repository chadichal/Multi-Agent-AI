# ResearchAI - Technical Quick Reference

## 🔧 API Endpoints

### Health & Status
```bash
GET /api/health                    # System health check
GET /api/metrics                   # Performance metrics
GET /api/research/{task_id}        # Get task status
```

### Research Operations
```bash
POST /api/research                 # Start research (blocking)
  ?query=<query>
  &complexity=<medium|high|low>
  
POST /api/research/stream          # Start research (streaming)
  ?query=<query>
  &complexity=<medium|high|low>

GET /api/report/{task_id}          # Get report (JSON)
GET /api/report/{task_id}/download # Download report
  ?format=<txt|md|json>
```

### Chat Operations
```bash
POST /api/chat                     # Quick chat response
  {"query": "...", "history": [...]}
```

### Document Management
```bash
POST /api/upload                   # Upload document
  (file: multipart form data)
```

### WebSocket
```
WS /ws/{task_id}                   # Real-time updates
```

---

## 🔑 Environment Variables (Minimal Setup)

```bash
# REQUIRED
OPENAI_API_KEY=sk-...

# RECOMMENDED (Free Alternatives)
GROQ_API_KEY=gsk_...
NEWS_API_KEY=...
WEATHER_API_KEY=...

# OPTIONAL
POSTGRES_URL=postgresql://...
REDIS_HOST=localhost
DEBUG=True
```

---

## 📦 Core Dependencies (Critical)

```bash
pip install fastapi uvicorn websockets pydantic
pip install openai groq
pip install newsapi-python yfinance
pip install langchain faiss-cpu sentence-transformers
pip install python-dotenv httpx
```

---

## 🚀 Quick Commands

### Start Backend
```bash
cd backend
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Start Frontend
```bash
cd frontend
npm install  # First time only
npm start    # Runs on localhost:3000
```

### Docker Compose
```bash
docker-compose up
# Backend: localhost:8000
# Frontend: localhost:3000
```

### Test API
```bash
# Health
curl http://localhost:8000/api/health

# Chat
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"query":"What is AI?"}'

# Research
curl -X POST "http://localhost:8000/api/research?query=AI%20in%20healthcare"

# Stream
curl -N http://localhost:8000/api/research/stream?query=news
```

---

## 📁 Project Structure

```
ResearchAI/
├── backend/
│   ├── app/
│   │   ├── main.py                    # FastAPI app
│   │   ├── agents/
│   │   │   ├── coordinator.py         # Orchestrator
│   │   │   ├── *_agent.py             # Individual agents
│   │   │   ├── news_agent.py          # NEW
│   │   │   ├── weather_agent.py       # NEW
│   │   │   └── economy_agent.py       # NEW
│   │   ├── models/
│   │   │   ├── llm_manager.py         # Deprecated
│   │   │   ├── llm_manager_improved.py # USE THIS
│   │   │   └── schemas.py
│   │   ├── rag/
│   │   │   ├── vector_store.py
│   │   │   ├── document_processor.py
│   │   │   └── embeddings.py
│   │   └── utils/
│   │       └── logger.py
│   ├── .env.example
│   ├── requirements.txt
│   └── docker-compose.yml
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── build/
├── IMPROVEMENT_GUIDE.md
├── IMPLEMENTATION_GUIDE.md
└── SUMMARY.md
```

---

## 🔄 Workflow

### 1. User sends query
```
Frontend: "Tell me about AI in healthcare"
         ↓
Backend API: /api/research
         ↓
```

### 2. Coordinator orchestrates
```
Planner (Planning)
   ↓
Research (Data gathering) → NewsAgent → yfinance → OpenWeather
   ↓
Analyzer (Insights)
   ↓
Writer (Report generation)
   ↓
Reviewer (Quality check)
   ↓
Return final report with citations
```

### 3. Response flow
```
Backend → WebSocket/HTTP → Frontend
Display report with sources
```

---

## 🧠 Agent Responsibilities

| Agent | Input | Process | Output |
|-------|-------|---------|--------|
| Planner | Query | Create research plan | Plan (steps, time) |
| Researcher | Query + Plan | Gather data + Search docs | Findings + sources |
| Analyzer | Findings | Extract insights + NER | Insights + entities |
| Writer | Insights + Citations | Format report | Markdown report |
| Reviewer | Report | Quality check | Final report |
| NewsAgent | Query | Search NewsAPI | Articles + citations |
| WeatherAgent | Location | OpenWeather API | Weather + forecast |
| EconomyAgent | Ticker | Yahoo Finance | Market data + analysis |

---

## 🔌 Integrations

### Data Sources (Easy to Add)
```python
# NewsAPI
await news_agent.fetch_news("query")

# OpenWeather
await weather_agent.get_weather_context("location")

# Yahoo Finance
await economy_agent.get_market_data("TICKER")
```

### LLM Providers (Easy to Switch)
```python
# OpenAI (Default)
llm = LLMManager(provider="openai", model_type="gpt-4")

# Groq (Fast, Free)
llm = LLMManager(provider="groq", model_type="mixtral-8x7b")

# Anthropic
llm = LLMManager(provider="anthropic", model_type="claude-3")

# Local
llm = LLMManager(provider="local", model_type="mistral-7b")
```

---

## 📊 Performance Targets

| Metric | Current | Target |
|--------|---------|--------|
| Response Time | 5-10s | 2-3s |
| Chat Response | 2-3s | <1s |
| News Fetch | 3-5s | <2s |
| Concurrent Users | 5 | 100+ |
| Data Accuracy | 85% | 95%+ |
| Uptime | 90% | 99.9% |

---

## 🐛 Common Issues & Fixes

### Backend won't start
```bash
# Check port
lsof -i :8000

# Check Python version
python --version  # Should be 3.10+

# Check imports
python -c "from backend.app.main import app"
```

### No API responses
```bash
# Check env vars
echo $OPENAI_API_KEY

# Check dependencies
pip list | grep openai

# Test API key
python -c "import openai; print(openai.__version__)"
```

### Frontend connection fails
```bash
# Verify backend is running
curl http://localhost:8000/api/health

# Check CORS
# In main.py, verify allow_origins includes frontend URL

# Check frontend API URL
# Check .env or hardcoded API URL
```

### Slow responses
```bash
# Check if using demo mode (LLM responses simulated)
# If API key is "demo-key", it's not using real API

# Check cache
redis-cli INFO

# Monitor logs
tail -f logs/research_ai.log
```

---

## 🔐 Security Checklist

```bash
# Before deploying to production:
- [ ] Use environment variables for secrets
- [ ] Remove DEBUG=True
- [ ] Set secure CORS origins
- [ ] Enable HTTPS
- [ ] Use secrets manager (AWS Secrets, HashiCorp Vault)
- [ ] Implement rate limiting
- [ ] Add authentication
- [ ] Validate user inputs
- [ ] Sanitize database queries
- [ ] Setup monitoring/alerts
```

---

## 📈 Scaling Steps

### Level 1: Single Server
- All components on one machine
- Good for: Development, testing
- Limit: ~50 concurrent users

### Level 2: Containerized (Docker)
- One container per service
- docker-compose for orchestration
- Good for: Small production
- Limit: ~500 concurrent users

### Level 3: Microservices (Kubernetes)
- Separate pods for each service
- Auto-scaling enabled
- Load balancing
- Good for: Medium production
- Limit: ~5,000 concurrent users

### Level 4: Distributed (Cloud)
- Multiple regions
- CDN for frontend
- Database replication
- Message queues
- Good for: Large production
- Limit: Unlimited

---

## 📚 Learning Path

1. **Day 1**: Read IMPROVEMENT_GUIDE.md
2. **Day 2**: Set up environment, get API keys
3. **Day 3**: Run IMPLEMENTATION_GUIDE quick start
4. **Day 4**: Test all endpoints
5. **Day 5**: Modify agents for custom use case
6. **Week 2**: Add prediction models
7. **Week 3**: Deploy to production

---

## 💡 Pro Tips

1. **Use Groq for free tier**: Fast responses, no cost
2. **Cache API responses**: Use Redis
3. **Parallel execution**: Run agents concurrently
4. **Stream long responses**: Better UX
5. **Add monitoring**: Sentry, DataDog
6. **Version your code**: Git, GitHub
7. **Test before deploy**: pytest
8. **Monitor costs**: Set OpenAI budget alerts

---

## 🎓 Advanced Topics

### 1. Fine-tuning
```python
# Train on your specific domain
from openai import Client
client.fine_tunes.create(
    training_file="file_id",
    model="gpt-3.5-turbo"
)
```

### 2. Custom Agents
```python
# Extend BaseAgent for new functionality
class CustomAgent(BaseAgent):
    async def process(self, context):
        # Your logic here
        pass
```

### 3. Knowledge Graphs
```python
# Use Neo4j for entity relationships
graph = GraphDatabase.driver("bolt://localhost")
```

### 4. Predictions
```python
# Use Prophet for time-series
from prophet import Prophet
model = Prophet()
forecast = model.fit(df).predict(future)
```

---

## 📞 Support Resources

- **Docs**: See IMPROVEMENT_GUIDE.md, IMPLEMENTATION_GUIDE.md
- **Issues**: Check troubleshooting section above
- **Community**: GitHub Discussions, Discord
- **Official Docs**: FastAPI, LangChain, OpenAI

---

**Last Updated**: May 2026
**Status**: Production-Ready with Enhancements
**Version**: 2.0+ (Enhanced)
