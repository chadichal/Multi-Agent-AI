import React, { useState, useRef, useEffect, useCallback } from 'react';
import axios from 'axios';
import ReactMarkdown from 'react-markdown';
import './App.css';

const API_URL = process.env.REACT_APP_API_URL || '';
function App() {
  const [query, setQuery] = useState('');
  const [messages, setMessages] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [researchId, setResearchId] = useState(null);
  const [report, setReport] = useState(null);
  const [agentStatus, setAgentStatus] = useState({ current: null, progress: 0, step: '', currentAgent: null });
  const [showReport, setShowReport] = useState(false);
  const [metrics, setMetrics] = useState(null);
  const messagesEndRef = useRef(null);
  const fileInputRef = useRef(null);

  // Auto-scroll to bottom
  const scrollToBottom = useCallback(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, []);

  useEffect(() => {
    scrollToBottom();
  }, [messages, scrollToBottom]);

  // Fetch metrics periodically
  useEffect(() => {
    const fetchMetrics = async () => {
      try {
        const response = await axios.get(`${API_URL}/api/metrics`);
        setMetrics(response.data);
      } catch (error) {
        console.error('Metrics error:', error);
      }
    };
    fetchMetrics();
    const interval = setInterval(fetchMetrics, 10000);
    return () => clearInterval(interval);
  }, []);

  const looksLikeResearchQuery = (text) => {
    const lower = text.toLowerCase();
    const keywords = ['research', 'analysis', 'compare', 'impact', 'report', 'trend', 'study', 'future', 'market'];
    return text.split(' ').length > 8 || keywords.some((keyword) => lower.includes(keyword));
  };

  const requestChatResponse = async (userText) => {
    const history = messages.slice(-6).map((msg) => ({
      role: msg.type === 'user' ? 'user' : 'assistant',
      content: msg.content
    }));

    const response = await axios.post(`${API_URL}/api/chat`, {
      query: userText,
      history
    });

    setMessages((prev) => [...prev, {
      type: 'assistant',
      content: response.data.response || 'I could not generate a response right now.',
      timestamp: new Date().toISOString()
    }]);
  };

  const startResearch = async (userText) => {
    setAgentStatus({ current: 'Planning', progress: 5, step: 'Initializing agents...', currentAgent: 'planner' });
    setShowReport(false);

    const response = await axios.post(`${API_URL}/api/research`, null, {
      params: { query: userText, complexity: 'high' }
    });
    
    const taskId = response.data.task_id;
    setResearchId(taskId);
    
    // Poll for status updates
    pollResearchStatus(taskId);
  };

  const handleSend = async () => {
    const userText = query.trim();
    if (!userText) return;

    setIsLoading(true);
    setMessages(prev => [...prev, {
      type: 'user', 
      content: userText,
      timestamp: new Date().toISOString()
    }]);
    setQuery('');

    try {
      const shouldResearch = looksLikeResearchQuery(userText);
      if (!shouldResearch) {
        setAgentStatus({ current: 'Assistant', progress: 100, step: 'Response generated', currentAgent: null });
        await requestChatResponse(userText);
        setIsLoading(false);
      } else {
        await startResearch(userText);
      }
    } catch (error) {
      console.error('Research error:', error);
      try {
        await requestChatResponse(userText);
        setAgentStatus({ current: 'Fallback', progress: 100, step: 'Research failed, assistant response delivered', currentAgent: null });
      } catch (chatError) {
        console.error('Fallback chat error:', chatError);
        setMessages(prev => [...prev, { 
          type: 'error', 
          content: 'Failed to start research and chat. Please check backend connection.',
          timestamp: new Date().toISOString()
        }]);
        setAgentStatus({ current: 'Error', progress: 0, step: 'Failed to start', currentAgent: null });
      } finally {
        setIsLoading(false);
      }
    }
  };

  const pollResearchStatus = async (taskId) => {
    const interval = setInterval(async () => {
      try {
        const response = await axios.get(`${API_URL}/api/research/${taskId}`);
        const data = response.data;
        
        // Update agent status
        const statusMessages = {
          'planner': { current: 'Planning', progress: 15, step: 'Creating research plan...', currentAgent: 'planner' },
          'researcher': { current: 'Researching', progress: 35, step: 'Searching and retrieving information...', currentAgent: 'researcher' },
          'analyzer': { current: 'Analyzing', progress: 55, step: 'Extracting key insights...', currentAgent: 'analyzer' },
          'writer': { current: 'Writing', progress: 75, step: 'Generating comprehensive report...', currentAgent: 'writer' },
          'reviewer': { current: 'Reviewing', progress: 90, step: 'Fact-checking and improving quality...', currentAgent: 'reviewer' }
        };
        
        if (data.current_agent && statusMessages[data.current_agent]) {
          setAgentStatus(statusMessages[data.current_agent]);
        }
        
        if (data.status === 'completed') {
          clearInterval(interval);
          setReport(data.final_report);
          setAgentStatus({ current: 'Complete', progress: 100, step: 'Research completed successfully!', currentAgent: null });
          
          setMessages(prev => [...prev, {
            type: 'assistant',
            content: `Research complete.\n\nQuality Score: ${(data.quality_score * 100).toFixed(1)}%\nExecution Time: ${data.execution_time?.toFixed(1)} seconds\n\nI generated a comprehensive report on "${data.query}". You can view it or download it below.`,
            timestamp: new Date().toISOString(),
            report: data.final_report
          }]);
          
          setIsLoading(false);
          setShowReport(true);
        } else if (data.status === 'failed') {
          clearInterval(interval);
          setMessages(prev => [...prev, {
            type: 'error',
            content: `Research failed: ${data.error || 'Unknown error'}`,
            timestamp: new Date().toISOString()
          }]);
          setIsLoading(false);
          setAgentStatus({ current: 'Failed', progress: 0, step: 'Research failed', currentAgent: null });
        }
      } catch (error) {
        console.error('Status poll error:', error);
      }
    }, 1500);
  };

  const downloadReport = async (format = 'txt') => {
    if (!researchId) return;
    
    try {
      const response = await axios.get(`${API_URL}/api/report/${researchId}/download`, {
        params: { format },
        responseType: 'blob'
      });
      
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `research_report_${researchId}.${format}`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error('Download error:', error);
    }
  };

  const uploadFile = async (event) => {
    const file = event.target.files[0];
    if (!file) return;
    
    const formData = new FormData();
    formData.append('file', file);
    formData.append('filename', file.name);
    
    try {
      const response = await axios.post(`${API_URL}/api/upload`, formData);
      setMessages(prev => [...prev, {
        type: 'system',
        content: `Document uploaded: ${file.name}\n\n${response.data.message}`,
        timestamp: new Date().toISOString()
      }]);
    } catch (error) {
      console.error('Upload error:', error);
      setMessages(prev => [...prev, {
        type: 'error',
        content: `Failed to upload ${file.name}`,
        timestamp: new Date().toISOString()
      }]);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const agentNames = ['planner', 'researcher', 'analyzer', 'writer', 'reviewer'];
  const isAgentWorking = (agent) => isLoading && (agentStatus.currentAgent ? agentStatus.currentAgent === agent : true);

  return (
    <div className="app">
      {/* Sidebar */}
      <div className="sidebar">
        <div className="logo">
          <div className="logo-icon"></div>
          <div className="logo-text">
            <h2>AI Research</h2>
            <p>Multi-Agent System</p>
          </div>
        </div>
        
        <div className="sidebar-section">
          <button className="upload-btn" onClick={() => fileInputRef.current.click()}>
            Upload Document
          </button>
          <input 
            type="file" 
            ref={fileInputRef} 
            onChange={uploadFile} 
            style={{ display: 'none' }}
            accept=".pdf,.docx,.txt,.md"
          />
        </div>
        
        {/* Agent Status */}
        <div className="agent-status-panel">
          <h3>Agent Status</h3>
          {agentNames.map((agent) => (
            <div key={agent} className="agent-status-item">
              <span className="agent-name">{agent.charAt(0).toUpperCase() + agent.slice(1)}</span>
              <div className={`status-dot ${isAgentWorking(agent) ? 'working' : 'idle'}`} />
            </div>
          ))}
        </div>
        
        {/* Progress */}
        {agentStatus.current && (
          <div className="progress-panel">
            <div className="progress-header">
              <span>{agentStatus.current}</span>
              <span>{agentStatus.progress}%</span>
            </div>
            <div className="progress-bar">
              <div className="progress-fill" style={{ width: `${agentStatus.progress}%` }} />
            </div>
            <p className="progress-step">{agentStatus.step}</p>
          </div>
        )}
        
        {/* Metrics */}
        {metrics && (
          <div className="metrics-panel">
            <h3>System Metrics</h3>
            <div className="metric-item">
              <span>Total Tasks</span>
              <span>{metrics.total_tasks || 0}</span>
            </div>
            <div className="metric-item">
              <span>Completed</span>
              <span>{metrics.completed_tasks || 0}</span>
            </div>
            <div className="metric-item">
              <span>Avg Quality</span>
              <span>{metrics.average_quality_score ? `${(metrics.average_quality_score * 100).toFixed(0)}%` : 'N/A'}</span>
            </div>
          </div>
        )}
        
        {/* Download Section */}
        {report && (
          <div className="download-panel">
            <h3>Download Report</h3>
            <button className="download-btn" onClick={() => downloadReport('txt')}>
              Download TXT
            </button>
            <button className="download-btn" onClick={() => downloadReport('md')}>
              Download Markdown
            </button>
          </div>
        )}
      </div>
      
      {/* Main Chat Area */}
      <div className="main-chat">
        <div className="chat-header">
          <h1>Multi-Agent AI Research Assistant</h1>
          <p>Professional AI assistant with automatic chat and research handling</p>
        </div>
        
        <div className="messages-container">
          {messages.length === 0 ? (
            <div className="welcome-screen">
              <h2>Welcome to AI Research Assistant</h2>
              <p>Ask me to research any topic, and I'll provide a comprehensive report with insights and citations.</p>
              <div className="example-queries">
                <p>Try asking:</p>
                <button onClick={() => setQuery("Impact of AI in Healthcare")}>
                  Impact of AI in Healthcare
                </button>
                <button onClick={() => setQuery("Future of Renewable Energy")}>
                  Future of Renewable Energy
                </button>
                <button onClick={() => setQuery("Blockchain Applications in Finance")}>
                  Blockchain Applications in Finance
                </button>
              </div>
            </div>
          ) : (
            <>
              {messages.map((msg, idx) => (
                <div key={idx} className={`message ${msg.type}`}>
                  <div className="message-avatar">
                    {msg.type === 'user' ? 'U' : msg.type === 'assistant' ? 'A' : 'S'}
                  </div>
                  <div className="message-content">
                    <ReactMarkdown>{msg.content}</ReactMarkdown>
                    {msg.timestamp && (
                      <div className="message-time">
                        {new Date(msg.timestamp).toLocaleTimeString()}
                      </div>
                    )}
                  </div>
                </div>
              ))}
              
              {isLoading && (
                <div className="loading-indicator">
                  <div className="typing-indicator">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                  <span>Agents are working...</span>
                </div>
              )}
              
              {/* Report Display */}
              {showReport && report && (
                <div className="report-preview">
                  <div className="report-header">
                    <h3>Research Report</h3>
                    <div className="report-actions">
                      <button onClick={() => downloadReport('txt')}>Download</button>
                    </div>
                  </div>
                  <div className="report-content">
                    <ReactMarkdown>{report.content?.substring(0, 2000) || 'Report content...'}</ReactMarkdown>
                    {report.content?.length > 2000 && (
                      <p className="report-truncate">... (report continues)</p>
                    )}
                  </div>
                </div>
              )}
              
              <div ref={messagesEndRef} />
            </>
          )}
        </div>
        
        {/* Input Area */}
        <div className="input-container">
          <textarea
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Enter your research question... (e.g., Impact of AI in Healthcare)"
            disabled={isLoading}
            rows={3}
          />
          <button 
            onClick={handleSend} 
            disabled={isLoading || !query.trim()}
            className="send-btn"
          >
            {isLoading ? 'Processing...' : 'Send'}
          </button>
        </div>
      </div>
    </div>
  );
}

export default App;