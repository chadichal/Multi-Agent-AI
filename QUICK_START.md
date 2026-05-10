# 🚀 ResearchAI - QUICK START (Fix ECONNREFUSED Error)

## ⚡ 30-Second Fix

**The Problem**: Frontend (localhost:3000) cannot connect to backend (localhost:8000)  
**The Solution**: **Start the backend first!**

### Step 1: Open Terminal/PowerShell
```bash
# Navigate to ResearchAI folder
cd C:\Users\dell\Desktop\ResearchAI
```

### Step 2: Start Backend (New Terminal/PowerShell Window)
```bash
# Option A (Easiest): Double-click this file
START_BACKEND.bat

# OR Option B (Manual): Run these commands
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Wait for**: `✅ ALL COMPONENTS INITIALIZED SUCCESSFULLY!`

### Step 3: Start Frontend (Different Terminal Window)
```bash
# Keep backend running, open NEW terminal

# Option A (Easiest): Double-click this file
START_FRONTEND.bat

# OR Option B (Manual): Run these commands
cd frontend
npm start
```

**Wait for**: `Compiled successfully!` and browser opens

### Step 4: Done! ✅
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- Chat with AI about any research topic!

---

## 📋 What You Can Research

Your AI can now answer questions about:

### 📚 **Society & Culture**
- Ancient civilizations (Egypt, Rome, Greece)
- World wonders
- Cultural movements
- **Example**: "Tell me about Ancient Egypt and the pyramids"

### ⚔️ **History & Great Leaders**
- Military commanders (Alexander, Napoleon, Caesar)
- Political leaders (Lincoln, Gandhi)
- Leadership strategies
- **Example**: "Who was Alexander the Great and what did he accomplish?"

### 🌍 **Wars & Conflicts**
- Ancient wars (Persian Wars, Trojan War)
- Modern wars (WWI, WWII)
- Historical impacts
- **Example**: "Tell me about World War II and its impact"

### 💰 **Economics & Finance**
- Major economies (USA, China, Japan)
- Economic indicators (GDP, inflation)
- Industries and markets
- **Example**: "Which countries have the largest economies?"

### 🏢 **Companies & Business**
- Tech giants (Apple, Microsoft, Google)
- Fortune 500 companies
- Industry sectors
- **Example**: "Compare Apple, Microsoft, and Google"

### 🔬 **Science & Technology**
- Quantum computing
- Artificial intelligence
- Biotechnology
- Renewable energy
- **Example**: "Explain quantum computing and its applications"

### 🧬 **Biology & Nature**
- Photosynthesis and respiration
- DNA and genetics
- Ecosystems and biodiversity
- **Example**: "How does photosynthesis work?"

### 🌐 **General Knowledge**
- World geography
- Human achievements
- Historical timelines
- **Example**: "What are the seven wonders of the world?"

---

## 🐛 Troubleshooting

### Issue: Still Getting ECONNREFUSED?

**Checklist**:
1. ✅ Backend terminal shows "Uvicorn running on http://0.0.0.0:8000"
2. ✅ Frontend terminal shows "Compiled successfully!"
3. ✅ Are they in DIFFERENT terminal windows? (Not same window)
4. ✅ Wait 10 seconds after starting backend before frontend

**If still failing**:
```bash
# Kill any process using port 8000
netstat -ano | findstr :8000
taskkill /PID <number> /F

# Restart backend
python -m uvicorn app.main:app --reload --port 8000
```

### Issue: Python/Node Not Found?

```bash
# Check if Python is installed
python --version  # Should show 3.10+

# Check if Node is installed
node --version  # Should show v14+

# If not found, install:
# Python: https://python.org
# Node: https://nodejs.org
```

### Issue: Backend Won't Start?

```bash
# Install requirements
cd backend
pip install -r requirements.txt

# Try again
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## ✅ Verification Checklist

Before using the system:

- [ ] Backend terminal shows ✅ components initialized
- [ ] Frontend browser shows chat interface
- [ ] Can type in chat input box
- [ ] Can send message (no connection errors)
- [ ] Receive AI response within 5 seconds
- [ ] No red errors in frontend console (F12)

---

## 🎮 Try These Test Queries

Copy and paste into the chat:

1. **"Explain the major civilizations in human history"**
   - Gets: Egypt, Rome, Greece, ancient societies

2. **"Tell me about Alexander the Great"**
   - Gets: Military conquests, legacy, achievements

3. **"What were the causes and impact of World War II?"**
   - Gets: Detailed war analysis

4. **"Which companies have the largest market capitalizations?"**
   - Gets: AAPL, MSFT, GOOGL, AMZN info

5. **"How do photosynthesis and cellular respiration relate?"**
   - Gets: Biology explanation with energy cycles

6. **"Explain quantum computing and its applications"**
   - Gets: Technical but clear explanation

7. **"What are the world's largest economies by GDP?"**
   - Gets: USA, China, Japan rankings

8. **"Tell me about artificial intelligence breakthroughs"**
   - Gets: Deep Learning, Transformers, LLMs

---

## 📊 System Architecture

```
Your Browser
   ↓ (http://localhost:3000)
React Frontend
   ↓ (HTTP/WebSocket)
FastAPI Backend (port 8000)
   ↓
Coordinator (Orchestrator)
   ├─ Planner Agent
   ├─ Researcher Agent
   ├─ Analyzer Agent
   ├─ Writer Agent
   └─ Reviewer Agent
   ↓
AI Model (ChatGPT/Groq/Local)
   ↓
Response → Browser ✅
```

**For this to work**: Backend MUST be running on port 8000 before frontend tries to connect.

---

## 🔧 Configuration (Optional)

If you want to use real AI API keys instead of demo mode:

### 1. Edit `backend\.env`

```bash
# Open backend\.env with Notepad or VS Code
# Add your API keys:

OPENAI_API_KEY=sk-your-key-here
# OR free alternative:
GROQ_API_KEY=gsk-your-key-here

# Optional - for live data:
NEWS_API_KEY=your-newsapi-key
WEATHER_API_KEY=your-openweather-key
```

### 2. Restart Backend
```bash
# Stop backend (Ctrl+C)
# Start again
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Test
- Chat should work better with real API
- Responses will be more accurate

---

## 📚 Full Documentation

For more details, read these files (in order):

1. **[SETUP_AND_TROUBLESHOOTING.md](SETUP_AND_TROUBLESHOOTING.md)** ← Start here if having issues
2. **[IMPLEMENTATION_GUIDE.md](IMPLEMENTATION_GUIDE.md)** ← Step-by-step setup
3. **[IMPROVEMENT_GUIDE.md](IMPROVEMENT_GUIDE.md)** ← Advanced features
4. **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** ← API endpoints & commands

---

## ⏱️ Time Estimates

| Task | Time |
|------|------|
| Install Python/Node | 5-10 min |
| First backend start | 2-3 min |
| First frontend start | 3-5 min |
| First successful chat | <1 min |
| Total first-time setup | 15-30 min |

---

## 🎯 Common Success Indicators

✅ **Backend running**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     ✅ ALL COMPONENTS INITIALIZED SUCCESSFULLY!
```

✅ **Frontend running**:
```
Compiled successfully!
You can now view ai-research-assistant-frontend in the browser.
Local: http://localhost:3000
```

✅ **Chat working**:
- Type question → Send → Response appears ← No errors

---

## 🚨 Emergency Restart

If everything is broken:

```bash
# Terminal 1: Kill everything
# Stop backend: Ctrl+C
# Stop frontend: Ctrl+C

# Clear npm cache
cd frontend
npm cache clean --force

# Reinstall
npm install

# Restart backend
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Restart frontend (new terminal)
cd frontend
npm start
```

---

## 💡 Pro Tips

1. **Keep both terminals open** - One for backend, one for frontend
2. **Don't close backend window** - Frontend can't connect if backend stops
3. **Refresh browser** (F5) - If you restart backend
4. **Check logs** - Backend terminal shows all errors
5. **Use correct ports** - Backend=8000, Frontend=3000 (don't change)

---

## 🎓 Next Steps After Getting Running

1. ✅ Get system running (above)
2. ✅ Ask sample questions (above)
3. 📖 Read IMPROVEMENT_GUIDE.md
4. 🔑 Add real API keys for better responses
5. 🚀 Deploy to production (see DEPLOYMENT guide)

---

## 📞 Support

If stuck:

1. **Read**: SETUP_AND_TROUBLESHOOTING.md
2. **Check**: Backend terminal for error messages
3. **Test**: `curl http://localhost:8000/api/health`
4. **Browser Console**: Press F12, check Console tab
5. **Reinstall**: `pip install -r requirements.txt` and `npm install`

---

## ✨ You're All Set!

Your multi-agent AI research assistant is ready to answer questions about:
- Societies & Civilizations
- History & Great Leaders  
- Wars & Conflicts
- Economics & Finance
- Companies & Business
- Science & Technology
- Biology & Nature
- General Knowledge

**Let's get started!** 🚀

```bash
# Final checklist:
☐ Opened Terminal
☐ Navigated to ResearchAI folder
☐ Double-clicked START_BACKEND.bat (or ran manually)
☐ Waited for ✅ initialization message
☐ Opened second Terminal
☐ Double-clicked START_FRONTEND.bat (or ran manually)
☐ Waited for "Compiled successfully!"
☐ Opened http://localhost:3000 in browser
☐ Sent test message
☐ Got response back

NOW: Go ask your AI anything! 💬
```

---

**Status**: ✅ Ready to Use
**Version**: 2.0+
**Last Updated**: May 2026
