# 🎯 FIRST TIME SETUP - CHECKLIST

## ✅ Prerequisites Check (5 minutes)

### 1. Python Installation
```bash
# Open PowerShell/CMD and run:
python --version
```
- [ ] Shows Python 3.10 or higher
- [ ] If not: Install from https://python.org

### 2. Node.js Installation  
```bash
# Open PowerShell/CMD and run:
node --version
```
- [ ] Shows v14 or higher
- [ ] If not: Install from https://nodejs.org

### 3. Repository Cloned/Extracted
- [ ] You have ResearchAI folder on Desktop
- [ ] Contains: backend/, frontend/, requirements.txt, etc.

---

## 🚀 First Time Setup (20 minutes)

### Step 1: Install Python Dependencies (5 minutes)
```bash
# Open PowerShell as Administrator
cd C:\Users\dell\Desktop\ResearchAI\backend

# Install requirements
pip install -r requirements.txt

# Should end with: Successfully installed [packages]
```
- [ ] No errors during pip install
- [ ] pip install completed successfully

### Step 2: Install Node Dependencies (5 minutes)
```bash
# Open new PowerShell/CMD
cd C:\Users\dell\Desktop\ResearchAI\frontend

# Install dependencies
npm install

# Should end with: added [X] packages in [time]
```
- [ ] No errors during npm install
- [ ] npm install completed successfully
- [ ] See node_modules folder created

### Step 3: Start Backend (3 minutes)
```bash
# From ResearchAI folder:
# Option A - EASIEST: Double-click START_BACKEND.bat

# OR Option B - Manual:
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**WAIT for this message**:
```
✅ ALL COMPONENTS INITIALIZED SUCCESSFULLY!
INFO: Uvicorn running on http://0.0.0.0:8000
```
- [ ] Backend terminal shows ✅ message
- [ ] No red errors
- [ ] Server running on port 8000

### Step 4: Start Frontend (3 minutes - NEW TERMINAL)
```bash
# Open NEW PowerShell/CMD (keep backend running!)
cd C:\Users\dell\Desktop\ResearchAI\frontend

# Option A - EASIEST: Double-click START_FRONTEND.bat

# OR Option B - Manual:
npm start
```

**WAIT for this message**:
```
Compiled successfully!
You can now view ai-research-assistant-frontend in the browser.
Local: http://localhost:3000
```
- [ ] Frontend terminal shows success
- [ ] Browser automatically opens to localhost:3000
- [ ] Chat interface is visible

### Step 5: Verify It Works (2 minutes)
```
1. Type in chat box: "Hello, what is artificial intelligence?"
2. Press Send or Enter
3. Wait 3-5 seconds for response
4. You should see AI response (no red errors)
```
- [ ] Chat interface responds
- [ ] No ECONNREFUSED errors
- [ ] No red console errors
- [ ] Response appears after 3-5 seconds

---

## ✅ First Chat Test Cases

Try these one by one:

### Test 1: Simple Question
```
User: "What is artificial intelligence?"
Expected: Full AI explanation appears
```
- [ ] Response appears
- [ ] Response makes sense
- [ ] No errors

### Test 2: History Question
```
User: "Tell me about ancient Egypt"
Expected: Information about Egypt, pyramids, Cleopatra, etc.
```
- [ ] Response appears
- [ ] Information is accurate
- [ ] No errors

### Test 3: Technology Question
```
User: "Explain quantum computing"
Expected: Explanation of quantum mechanics, qubits, applications
```
- [ ] Response appears
- [ ] Technical but understandable
- [ ] No errors

### Test 4: Business Question
```
User: "Compare Apple and Microsoft"
Expected: Comparison of companies, market caps, products, etc.
```
- [ ] Response appears
- [ ] Includes company info
- [ ] No errors

### Test 5: Science Question
```
User: "How does photosynthesis work?"
Expected: Biology explanation with CO2, glucose, oxygen
```
- [ ] Response appears
- [ ] Scientifically accurate
- [ ] No errors

---

## 🎉 Success Indicators

If you see ALL of these, you're done:

- [ ] Backend terminal shows ✅ initialization
- [ ] Frontend terminal shows "Compiled successfully!"
- [ ] Browser shows chat interface
- [ ] You can type in chat box
- [ ] You can click Send button
- [ ] Response appears in 3-5 seconds
- [ ] No red errors anywhere
- [ ] Multiple test queries work

---

## 🐛 If Something Fails

### Frontend shows "ECONNREFUSED"
```bash
# Solution: Backend not running
# 1. Stop frontend (Ctrl+C)
# 2. Check backend terminal - does it show ✅?
# 3. If not, restart it
# 4. Wait 3 seconds
# 5. Start frontend again
```

### "Port 8000 already in use"
```bash
# Solution: Another process using port 8000
# 1. Stop backend
# 2. Run: netstat -ano | findstr :8000
# 3. Note the PID number
# 4. Run: taskkill /PID [number] /F
# 5. Restart backend
```

### "pip: command not found"
```bash
# Solution: Python not in PATH
# 1. Reinstall Python from python.org
# 2. CHECK: "Add Python to PATH" during install
# 3. Open new PowerShell (it will load new PATH)
# 4. Try pip install again
```

### "npm: command not found"
```bash
# Solution: Node not installed
# 1. Install Node.js from nodejs.org
# 2. Open new PowerShell (it will load new PATH)
# 3. Try npm install again
```

### "ModuleNotFoundError" in backend
```bash
# Solution: Dependencies not installed
cd backend
pip install -r requirements.txt
# Restart backend
```

### "Cannot find module" in frontend
```bash
# Solution: Dependencies not installed
cd frontend
npm cache clean --force
rm -r node_modules
npm install
# Restart frontend
```

---

## 📞 Getting Help

If stuck on a specific error:

1. **Copy the error message**
2. **Read**: SETUP_AND_TROUBLESHOOTING.md
3. **Search** for error text in that file
4. **Follow** the suggested solution

---

## 🎓 Next Steps After Setup

### Immediate (Right After Success)
- [ ] Try all 5 test queries above
- [ ] Explore chat interface
- [ ] Ask custom research questions
- [ ] Verify responses are helpful

### Short Term (Next Few Hours)
- [ ] Read QUICK_START.md for all features
- [ ] Try different research topics
- [ ] Note any issues for documentation
- [ ] Customize if using real API keys

### Medium Term (Next Few Days)
- [ ] Read IMPLEMENTATION_GUIDE.md
- [ ] Add real OpenAI or Groq API keys (optional)
- [ ] Explore advanced features
- [ ] Add custom research data (optional)

### Long Term (Next Weeks)
- [ ] Read IMPROVEMENT_GUIDE.md
- [ ] Set up production deployment
- [ ] Configure monitoring
- [ ] Add advanced features

---

## 📊 Setup Troubleshooting Matrix

| Symptom | Likely Cause | Solution |
|---------|------------|----------|
| ECONNREFUSED | Backend not running | Start backend first |
| Port 8000 in use | Process using port | Kill process, restart |
| ModuleNotFoundError | Missing Python packages | `pip install -r requirements.txt` |
| npm error | Missing Node packages | `npm install` |
| Compiled with errors | React issue | `npm cache clean --force` & reinstall |
| Slow responses | Local LLM running | Add real API key or wait |
| No response | Backend crashed | Check backend terminal, restart |
| Chat won't send | Frontend not compiled | Wait for "Compiled successfully!" |

---

## ⏱️ Timeline

| Phase | Duration | Status |
|-------|----------|--------|
| Prerequisites check | 5 min | ☐ Do first |
| Python dependencies | 5 min | ☐ Second |
| Node dependencies | 5 min | ☐ Third |
| Start backend | 3 min | ☐ Fourth |
| Start frontend | 3 min | ☐ Fifth |
| First chat test | 2 min | ☐ Sixth |
| **Total** | **~23 min** | ✅ Ready! |

---

## 📋 Final Checklist

Complete ALL items below before considering setup done:

### System Running
- [ ] Backend window open, shows ✅ initialization
- [ ] Frontend window open, shows "Compiled successfully!"
- [ ] Browser tab open at http://localhost:3000
- [ ] Chat interface visible

### Verified Working
- [ ] Can type in chat box
- [ ] Can click Send button
- [ ] Response appears in 3-5 seconds
- [ ] No ECONNREFUSED errors
- [ ] No red console errors
- [ ] Test query 1: "What is AI?" ✓
- [ ] Test query 2: "Ancient Egypt?" ✓
- [ ] Test query 3: "Quantum computing?" ✓

### Ready for Use
- [ ] Understand how to restart if needed
- [ ] Know location of documentation files
- [ ] Know how to add API keys (optional)
- [ ] Saved these instructions somewhere

---

## 🎉 Celebration Point!

Once you reach this point:
```
✅ Backend running ✅
✅ Frontend compiled ✅
✅ Chat responding ✅
✅ No errors anywhere ✅

YOU ARE DONE!

Time to start researching with AI! 🚀
```

---

## 💡 Pro Tips

1. **Always start backend first** - Frontend can't connect if backend not running
2. **Use separate terminal windows** - Don't try to run both in same window
3. **Be patient** - First-time npm install can take 5+ minutes
4. **Check terminal outputs** - Backend/frontend terminals show useful error info
5. **Press F12** - Browser console shows client-side errors if needed

---

## 🔄 Daily Usage (After Setup)

Every time you want to use the system:

```bash
# Terminal 1:
cd C:\Users\dell\Desktop\ResearchAI
START_BACKEND.bat

# Terminal 2 (wait 3 seconds):
cd C:\Users\dell\Desktop\ResearchAI
START_FRONTEND.bat

# Then: Open http://localhost:3000 in browser
# Done!
```

Or use: `START_SERVERS.bat` to run both at once (if configured)

---

**Good luck! You've got this! 🚀**

Once complete: Read [QUICK_START.md](QUICK_START.md) for full feature guide.
