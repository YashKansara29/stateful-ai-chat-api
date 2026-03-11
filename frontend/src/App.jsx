import { useState, useRef, useEffect } from 'react';
import './App.css'; // Importing our standard CSS file

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [sessionId, setSessionId] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  // Auto-scroll to bottom
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };
  useEffect(() => { scrollToBottom() }, [messages]);

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage = { role: 'user', content: input };
    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      const response = await fetch('http://127.0.0.1:8000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          session_id: sessionId,
          message: userMessage.content
        })
      });

      if (!response.ok) throw new Error("API Error");

      const data = await response.json();
      
      if (!sessionId) setSessionId(data.session_id);

      const aiMessage = { role: 'model', content: data.reply };
      setMessages((prev) => [...prev, aiMessage]);

    } catch (error) {
      console.error("Failed to fetch:", error);
      setMessages((prev) => [...prev, { role: 'model', content: "Error connecting to AI." }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-container">
      <div className="chat-window">
        
        <header className="chat-header">
          <h1>Neural Chat Interface</h1>
          <div className="header-credits">
            <span>Developed by Yash</span>
            <span className="dot-separator">•</span>
            <span>Powered by Gemini AI</span>
          </div>
          <p className="session-info">
            {sessionId ? `System Active | Session ID: ${sessionId.slice(0,8)}` : 'Initializing core systems...'}
          </p>
        </header>

        <div className="chat-history">
          {messages.length === 0 ? (
            <div className="empty-state">Send a message to start the conversation!</div>
          ) : (
            messages.map((msg, index) => (
              <div key={index} className={`message-row ${msg.role === 'user' ? 'user-row' : 'ai-row'}`}>
                <div className={`message-bubble ${msg.role === 'user' ? 'user-bubble' : 'ai-bubble'}`}>
                  {msg.content}
                </div>
              </div>
            ))
          )}
          {isLoading && (
            <div className="message-row ai-row">
              <div className="message-bubble ai-bubble loading">Thinking...</div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        <form onSubmit={sendMessage} className="chat-input-area">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Type your message..."
            disabled={isLoading}
          />
          <button type="submit" disabled={isLoading}>Send</button>
        </form>

      </div>
    </div>
  );
}

export default App;