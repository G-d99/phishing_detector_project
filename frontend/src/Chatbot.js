import React, { useState } from "react";

export default function Chatbot() {
  const [input, setInput] = useState("");
  const [chat, setChat] = useState([]);
  const [file, setFile] = useState(null);

  const handleSend = async () => {
    if (!input.trim() && !file) return;

    const userMessage = { sender: "user", text: input || file?.name };
    setChat([...chat, userMessage]);

    try {
      let result;
      if (file) {
        const formData = new FormData();
        formData.append("file", file);
        const response = await fetch("http://127.0.0.1:8000/detect-file", {
          method: "POST",
          body: formData
        });
        result = await response.json();
      } else {
        const response = await fetch("http://127.0.0.1:8000/detect", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ input_text: input })
        });
        result = await response.json();
      }

      const botMessage = {
        sender: "bot",
        text: `
최종 판정: ${result.final_judgement}
위협 유형: ${result.threat_type || "없음"}
피싱 세부 유형: ${result.phishing_subtype || "없음"}
판단 근거: ${result.reasoning.join(", ")}
위험 점수: ${result.risk_score}
권장 대응: ${result.recommended_action}
        `
      };
      setChat(prev => [...prev, botMessage]);
    } catch (err) {
      setChat(prev => [...prev, { sender: "bot", text: "서버 연결 오류입니다." }]);
    }

    setInput("");
    setFile(null);
  };

  return (
    <div style={{ width: "500px", margin: "20px auto" }}>
      <div style={{ height: "400px", overflowY: "scroll", border: "1px solid #ccc", padding: "10px" }}>
        {chat.map((msg, idx) => (
          <div key={idx} style={{ textAlign: msg.sender === "user" ? "right" : "left", margin: "5px 0" }}>
            <b>{msg.sender}:</b> {msg.text}
          </div>
        ))}
      </div>
      <input
        type="text"
        value={input}
        onChange={e => setInput(e.target.value)}
        onKeyPress={e => e.key === "Enter" && handleSend()}
        style={{ width: "70%", padding: "8px" }}
        placeholder="URL, 텍스트 입력"
      />
      <input type="file" onChange={e => setFile(e.target.files[0])} style={{ width: "20%" }} />
      <button onClick={handleSend} style={{ width: "8%" }}>전송</button>
    </div>
  );
}

