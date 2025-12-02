// frontend/src/Chatbot.jsx
import React, { useState } from "react";
import { detectThreat } from "./api";

export default function Chatbot() {
  const [input, setInput] = useState("");
  const [chat, setChat] = useState([]);

  const handleSend = async () => {
    const userMessage = { sender: "user", text: input };
    setChat([...chat, userMessage]);
    const result = await detectThreat(input);
    const botMessage = { sender: "bot", text: JSON.stringify(result, null, 2) };
    setChat([...chat, userMessage, botMessage]);
    setInput("");
  };

  return (
    <div>
      <div style={{height: "300px", overflowY:"scroll", border:"1px solid #ccc"}}>
        {chat.map((msg, idx) => <div key={idx}><b>{msg.sender}</b>: {msg.text}</div>)}
      </div>
      <input value={input} onChange={e => setInput(e.target.value)} />
      <button onClick={handleSend}>전송</button>
    </div>
  );
}