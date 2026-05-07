import { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import ReactMarkdown from 'react-markdown';
import './App.css';

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  
  // Ref for auto-scrolling
  const messagesEndRef = useRef(null);

  // Auto-scroll to bottom whenever messages array changes
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };
  useEffect(() => {
    scrollToBottom();
  }, [messages, isLoading]);

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage = input;
    
    // Capture the current conversation + the new message
    const updatedMessages = [...messages, { role: 'user', content: userMessage }];
    
    // Update the UI immediately
    setMessages(updatedMessages);
    setInput('');
    setIsLoading(true);

    try {
      // UPGRADE: Send the entire 'updatedMessages' array to the backend!
      const response = await axios.post('http://localhost:8000/chat', {
        messages: updatedMessages
      });
      
      setMessages(prev => [...prev, { role: 'ai', content: response.data.reply }]);
    } catch (error) {
      console.error("API Error:", error);
      setMessages(prev => [...prev, { 
        role: 'ai', 
        content: '**Error:** Cannot connect to the local server.' 
      }]);
    } finally {
      setIsLoading(false);
    }
  };
  
  return (
    <div className="app-container">
      <header className="header">
        Nexus Medical AI Analyst 🔬
      </header>
      
      <main className="chat-window">
        {messages.length === 0 ? (
          <div style={{ textAlign: 'center', color: '#94A3B8', marginTop: '2rem' }}>
            <h2>Welcome to Nexus AI</h2>
            <p>I can analyze patient CSV data or answer medical queries.</p>
          </div>
        ) : (
          messages.map((msg, index) => (
            <div key={index} className={`message-wrapper ${msg.role}`}>
              <div className={`message-bubble ${msg.role}`}>
                {msg.role === 'user' ? (
                  msg.content
                ) : (
                  <ReactMarkdown>{msg.content}</ReactMarkdown>
                )}
              </div>
            </div>
          ))
        )}

        {/* Animated Typing Indicator */}
        {isLoading && (
          <div className="message-wrapper ai">
            <div className="message-bubble ai">
              <div className="typing-indicator">
                <div className="dot"></div>
                <div className="dot"></div>
                <div className="dot"></div>
              </div>
            </div>
          </div>
        )}
        
        {/* Invisible div to scroll to */}
        <div ref={messagesEndRef} />
      </main>

      <form onSubmit={sendMessage} className="input-form">
        <input 
          type="text" 
          className="chat-input"
          value={input} 
          onChange={(e) => setInput(e.target.value)} 
          placeholder="Type your query here..."
          disabled={isLoading}
          autoFocus
        />
        <button type="submit" className="send-btn" disabled={isLoading || !input.trim()}>
          {isLoading ? 'Thinking' : 'Send'}
        </button>
      </form>
    </div>
  );
}

export default App;