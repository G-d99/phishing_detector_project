import React, { useState } from 'react';
import './Chatbot.css'; // CSS 스타일링용 (선택)

function Chatbot() {
  const [messages, setMessages] = useState([
    { from: 'bot', text: '안녕하세요! URL이나 텍스트를 입력하면 피싱/악성 여부를 판별합니다.' }
  ]);
  const [input, setInput] = useState('');

  const handleSend = async () => {
    if (!input.trim()) return;

    // 사용자의 메시지 추가
    setMessages(prev => [...prev, { from: 'user', text: input }]);

    // 백엔드 API 호출 (FastAPI 연결 예정)
    try {
      const response = await fetch("http://127.0.0.1:8000/detect", {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text: input })
      });
      const data = await response.json();

      // 챗봇 메시지 추가
      setMessages(prev => [...prev, { from: 'bot', text: `최종 판정: ${data.final_result}\n위협 유형: ${data.threat_type || '없음'}` }]);
    } catch (err) {
      setMessages(prev => [...prev, { from: 'bot', text: '서버 연결 오류입니다.' }]);
    }

    setInput('');
  };

  return (
    <div className="chatbot-container">
      <div className="chat-window">
        {messages.map((msg, idx) => (
          <div key={idx} className={`chat-message ${msg.from}`}>
            {msg.text}
          </div>
        ))}
      </div>
      <div className="chat-input">
        <input 
          type="text" 
          value={input} 
          onChange={e => setInput(e.target.value)}
          onKeyPress={e => e.key === 'Enter' && handleSend()}
          placeholder="URL 또는 메시지를 입력하세요"
        />
        <button onClick={handleSend}>전송</button>
      </div>
    </div>
  );
}

export default Chatbot;
