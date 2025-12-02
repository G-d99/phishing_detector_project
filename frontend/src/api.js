// 예: src/api.js
const API_URL = "http://127.0.0.1:8000";

async function detectThreat(inputText) {
  const res = await fetch(`${API_URL}/detect`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ input_text: inputText })
  });
  return res.json();
}
