const messagesEl = document.getElementById("messages");
const form = document.getElementById("chatForm");
const input = document.getElementById("userInput");
const msgCountEl = document.getElementById("msgCount");
const lastIntentEl = document.getElementById("lastIntent");

let count = 1;
const historyLog = ["Nova: Hello! I'm Nova, your Day 35 AI Chatbot."];

function formatText(text) {
  let safe = text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
  safe = safe.replace(/```python\n?([\s\S]*?)```/g, "<pre>$1</pre>");
  safe = safe.replace(/`([^`]+)`/g, "<code>$1</code>");
  safe = safe.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  safe = safe.replace(/\n/g, "<br>");
  return safe;
}

function addMessage(role, html, metaText) {
  const div = document.createElement("div");
  div.className = `msg ${role}`;
  div.innerHTML = `
    <div class="avatar">${role === "user" ? "U" : "N"}</div>
    <div class="bubble">
      <div class="text">${html}</div>
      ${metaText ? `<div class="meta">${metaText}</div>` : ""}
    </div>
  `;
  messagesEl.appendChild(div);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  count++;
  msgCountEl.textContent = count;
  return div;
}

async function sendMessage(text) {
  if (!text.trim()) return;
  const time = new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  addMessage("user", formatText(text), `<span>${time}</span>`);
  historyLog.push(`You: ${text}`);
  input.value = "";

  const typingDiv = addMessage("bot", `<div class="typing"><span></span><span></span><span></span></div>`, "");
  count--;

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });
    const data = await res.json();
    typingDiv.remove();
    const conf = Math.round((data.confidence || 0) * 100);
    addMessage("bot", formatText(data.reply), `<span>intent: ${data.intent}</span><span>confidence: ${conf}%</span><span>${data.timestamp}</span>`);
    lastIntentEl.textContent = data.intent;
    historyLog.push(`Nova [${data.intent}]: ${data.reply}`);
  } catch (err) {
    typingDiv.remove();
    addMessage("bot", "Could not reach Flask backend. Make sure <code>app.py</code> is running!", "");
  }
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  sendMessage(input.value);
});

document.getElementById("quickPrompts").addEventListener("click", (e) => {
  const btn = e.target.closest("button");
  if (btn) sendMessage(btn.dataset.q);
});

document.getElementById("clearChatBtn").addEventListener("click", () => {
  messagesEl.innerHTML = "";
  count = 0;
  addMessage("bot", "Started a fresh conversation! Ask Nova anything.", `<span>intent: greeting</span>`);
  historyLog.length = 0;
});

document.getElementById("themeBtn").addEventListener("click", () => {
  document.body.classList.toggle("light");
});

document.getElementById("exportBtn").addEventListener("click", () => {
  const blob = new Blob([historyLog.join("\n\n")], { type: "text/plain" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "nova_chat_transcript.txt";
  a.click();
});
