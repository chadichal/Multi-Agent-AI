# ResearchAI - Complete Setup & Troubleshooting Guide

## ❌ Problem: ECONNREFUSED Error

**What this means**: The frontend (port 3000) **cannot connect to the backend** (port 8000) because **the backend is not running**.

## ✅ Solution (Quick Fix - 5 Minutes)

### Step 1: Start the Backend Server

**Option A: Use the startup script (Easiest)**
```bash
# In ResearchAI folder, double-click:
START_BACKEND.bat
```

**Option B: Manual start**
```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 2: In a NEW terminal, start the Frontend

**Option A: Use the startup script (Easiest)**
```bash
# In ResearchAI folder, double-click:
START_FRONTEND.bat
```

**Option B: Manual start**
```bash
cd frontend
npm start
```

You should see:
```
Compiled successfully!
You can now view ai-research-assistant-frontend in the browser.
Local:            http://localhost:3000
```

### Step 3: Test the Connection

Open browser to `http://localhost:3000`

If you see the chat interface, **you're connected!** ✅

---

## 🔧 Step-by-Step Setup (For First Time)

### Prerequisites Check

1. **Python 3.10+**
```bash
python --version
# Should show: Python 3.10.x or higher
```

If not installed, download from: https://www.python.org/downloads/

2. **Node.js 14+**
```bash
node --version
npm --version
# Should show: v14.x or higher
```

If not installed, download from: https://nodejs.org/

3. **Git** (optional but recommended)
```bash
git --version
```

### Setup Steps

#### A. Backend Setup

```bash
# 1. Navigate to backend folder
cd backend

# 2. Create .env file from template
copy .env.example .env

# 3. Edit .env file with your API keys (use Notepad or VS Code)
# Edit: backend\.env
# Add at minimum:
#   OPENAI_API_KEY=sk-...
#   (or use free: GROQ_API_KEY=gsk_...)

# 4. Install Python dependencies
pip install -r requirements.txt

# 5. Test the backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Expected output:
# INFO:     Application startup complete
# INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

#### B. Frontend Setup

```bash
# 1. Navigate to frontend folder
cd frontend

# 2. Install dependencies (first time only)
npm install

# 3. Create .env file if needed
# Check if frontend\ai-research-assistant\package.json exists

# 4. Start frontend
npm start

# Expected: Browser opens to http://localhost:3000
```

---

## 🐛 Troubleshooting ECONNREFUSED

### Issue 1: Backend Won't Start

**Error**: `Address already in use` or `Port 8000 in use`

**Solution**:
```bash
# Find what's using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with actual number)
taskkill /PID <PID> /F

# Or use a different port
python -m uvicorn app.main:app --port 8001
```

### Issue 2: Frontend Still Shows ECONNREFUSED

**Checklist**:
- [ ] Backend is running on port 8000 (check terminal)
- [ ] Frontend is running on port 3000 (check terminal)
- [ ] Both terminals show "✅" success messages
- [ ] No error messages in backend terminal
- [ ] Frontend terminal shows "Compiled successfully!"

**Solution**:
```bash
# 1. Stop everything (Ctrl+C in both terminals)

# 2. Clear npm cache
cd frontend
npm cache clean --force

# 3. Reinstall dependencies
rm -rf node_modules package-lock.json
npm install

# 4. Start fresh
npm start
```

### Issue 3: Backend Not Initializing Components

**Error in backend**:
```
❌ STARTUP FAILED: [error message]
```

**Solution**:
```bash
# 1. Check Python version
python --version  # Should be 3.10+

# 2. Reinstall requirements
pip install -r requirements.txt --upgrade

# 3. Check if .env file exists
# backend\.env must exist

# 4. Run with verbose logging
set PYTHONUNBUFFERED=1
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 --log-level debug
```

### Issue 4: Missing Dependencies

**Error**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**:
```bash
cd backend
pip install fastapi uvicorn pydantic python-dotenv
pip install -r requirements.txt
```

---

## 🧪 Testing Each Component

### Test 1: Backend Health Check

```bash
# In terminal/PowerShell
curl http://localhost:8000/api/health

# Or in browser:
# http://localhost:8000/api/health

# Expected response:
# {
#   "status": "healthy",
#   "components": {...}
# }
```

### Test 2: Chat API

```bash
curl -X POST http://localhost:8000/api/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"query\":\"What is AI?\"}"

# Expected: JSON response with answer
```

### Test 3: Frontend Connection

1. Open http://localhost:3000 in browser
2. Open Developer Tools (F12)
3. Go to Console tab
4. Should show NO errors
5. Send a message - should get response

### Test 4: Research API

```bash
curl -X POST "http://localhost:8000/api/research?query=impact%20of%20AI%20in%20healthcare"

# Expected: Task ID and initial response
```

---

## 📊 Expected Output When Working

### Backend Terminal (START_BACKEND.bat)
```
================================================================================
  Multi-Agent AI Research Assistant - BACKEND ONLY
================================================================================

✅ Python found

======================================================================
    STARTING BACKEND SERVER
======================================================================

🚀 Backend starting on: http://localhost:8000
📊 Health check: http://localhost:8000/api/health
💬 Chat API: http://localhost:8000/api/chat
🔍 Research API: http://localhost:8000/api/research

Press Ctrl+C to stop the server

======================================================================

INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     ========================================...
INFO:     ✅ ALL COMPONENTS INITIALIZED SUCCESSFULLY!
```

### Frontend Terminal (START_FRONTEND.bat)
```
npm start

> ai-research-assistant-frontend@2.0.0 start
> react-scripts start

Compiled successfully!

You can now view ai-research-assistant-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.0.9:3000
```

### Browser Console (Should show NO errors)
```
✓ No errors
✓ No warnings about connection
✓ Chat messages appearing in real-time
```

---

## 🎯 Quick Checklist

### Before Running
- [ ] Python 3.10+ installed
- [ ] Node.js 14+ installed
- [ ] Git installed (optional)
- [ ] backend/.env file exists
- [ ] backend/requirements.txt exists
- [ ] frontend/package.json exists

### Running Backend
- [ ] Terminal shows "Uvicorn running"
- [ ] No errors in logs
- [ ] Health check returns 200
- [ ] Port 8000 is accessible

### Running Frontend
- [ ] Terminal shows "Compiled successfully"
- [ ] Browser shows page (no 404)
- [ ] No console errors
- [ ] Can type in chat input

### Connection Test
- [ ] Can send chat message
- [ ] Receives response within 5 seconds
- [ ] No ECONNREFUSED errors
- [ ] Backend terminal shows activity

---

## 📞 Common Error Messages & Solutions

| Error | Cause | Solution |
|-------|-------|----------|
| `ECONNREFUSED` | Backend not running | Start backend first |
| `Address already in use` | Port 8000 taken | Kill process or use different port |
| `ModuleNotFoundError` | Missing Python package | `pip install -r requirements.txt` |
| `npm ERR!` | Node/npm issue | `npm cache clean --force` then `npm install` |
| `localhost:3000 refused` | Frontend not running | Start frontend in new terminal |
| `No module named 'pydantic'` | Missing dependency | `pip install pydantic` |

---

## 🚀 Full System Test (5 Minutes)

### Run These Commands

```bash
# Terminal 1: Backend
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Wait for: "Application startup complete"
```

```bash
# Terminal 2: Frontend
cd frontend
npm start

# Wait for: "Compiled successfully!"
```

```bash
# Terminal 3: Test API (or use browser/Postman)
# Test health check
curl http://localhost:8000/api/health

# Test chat
curl -X POST http://localhost:8000/api/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"query\":\"What is artificial intelligence?\"}"
```

### Expected Results
✅ Backend healthy
✅ Frontend loads at localhost:3000
✅ Chat responds with AI answer
✅ No ECONNREFUSED errors

---

## 🎓 Understanding the Architecture

```
Browser (localhost:3000)
    ↓
Frontend (React) 
    ↓ HTTP/WebSocket
Backend API (localhost:8000)
    ↓
Coordinator (Orchestrates agents)
    ├─ Planner Agent
    ├─ Research Agent
    ├─ Analyzer Agent
    ├─ Writer Agent
    └─ Reviewer Agent
    ↓
LLM (ChatGPT/Groq/Local)
    ↓
Response → Browser
```

For ECONNREFUSED to be fixed: **Backend must be running on port 8000 BEFORE frontend tries to connect**

---

## 📚 Next Steps

1. **Follow Quick Fix** (above) to get running
2. **Set API keys** in `.env` file
3. **Test all endpoints** using curl commands
4. **Read IMPLEMENTATION_GUIDE.md** for features
5. **Test with real queries** about world resources

---

## 💬 Testing with Sample Queries

Once system is working, try these research queries:

**Society & Culture**
```
"Explain major civilizations in human history"
```

**Economics**
```
"Analyze global economic trends 2024-2025"
```

**Companies**
```
"Compare top tech companies: AAPL, MSFT, GOOGL"
```

**Science**
```
"Explain quantum computing and its applications"
```

**Biology**
```
"How do photosynthesis and cellular respiration work?"
```

**General Knowledge**
```
"What are the seven wonders of the world?"
```

---

## 🔗 Useful Resources

- **Python**: https://python.org
- **Node.js**: https://nodejs.org
- **FastAPI**: https://fastapi.tiangolo.com
- **React**: https://react.dev
- **Troubleshooting**: Check backend logs for detailed errors

---

**Status**: Production Ready ✅
**Last Updated**: May 2026
**Version**: 2.0+
