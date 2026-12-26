const META = {
  overview: ["Command Overview", "Unified production AI & ML system integrating Days 35–45"],
  chatbot: ["Nova AI Chatbot", "TF-IDF + Cosine Similarity NLP assistant"],
  house: ["House Price ML", "RandomForestRegressor real estate valuation"],
  student: ["Student Predictor", "LogisticRegression pass/fail probability"],
  spam: ["Spam NLP Shield", "TF-IDF + Multinomial Naive Bayes classifier"],
  sentiment: ["Sentiment Analyzer", "Real-time polarity & keyword extraction"],
  automation: ["Automation Hub", "Integrated Day 43 workflow digest bot"],
  api: ["REST API Docs", "JSON endpoints ready for frontend or mobile apps"],
};

document.querySelectorAll(".m-btn").forEach(btn => {
  btn.onclick = () => {
    const v = btn.dataset.view;
    document.querySelectorAll(".m-btn").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".view").forEach(p => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById("v-" + v).classList.add("active");
    document.getElementById("pageTitle").textContent = META[v][0];
    document.getElementById("pageSub").textContent = META[v][1];
  };
});

function syncState(data) {
  if (data.stats) {
    document.getElementById("k-total").textContent = data.stats.total_inferences;
    document.getElementById("k-chats").textContent = data.stats.chats;
    document.getElementById("k-preds").textContent = data.stats.predictions;
    document.getElementById("k-auto").textContent = data.stats.automations;
  }
  if (data.activity) {
    document.getElementById("feed").innerHTML = data.activity.map(a =>
      `<div class="feed-item"><div><b>${a.module}</b> · ${a.detail}</div><span>${a.result} (${a.time})</span></div>`
    ).join("");
  }
}

async function postJSON(url, body) {
  const res = await fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  const data = await res.json();
  syncState(data);
  return data;
}

fetch("/api/overview").then(r => r.json()).then(syncState);

document.getElementById("chatForm").onsubmit = async (e) => {
  e.preventDefault();
  const inp = document.getElementById("chatInput");
  const msg = inp.value.trim();
  if (!msg) return;
  const log = document.getElementById("chatLog");
  log.innerHTML += `<div class="cmsg user">${msg}</div>`;
  inp.value = "";
  const d = await postJSON("/api/chat", { message: msg });
  const reply = d.reply.replace(/\n/g, "<br>").replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  log.innerHTML += `<div class="cmsg bot"><strong>Nova [${d.intent}]:</strong> ${reply}</div>`;
  log.scrollTop = log.scrollHeight;
};

async function runHouse() {
  const d = await postJSON("/api/predict/house", {
    sqft: +h_sqft.value, bedrooms: +h_beds.value, bathrooms: +h_baths.value, age: +h_age.value, location_score: +h_loc.value
  });
  document.getElementById("res-house").innerHTML = `<span class="sub">Estimated Market Value</span><div class="big-val">${d.formatted}</div><small>${d.per_sqft} per sq.ft</small>`;
}

async function runStudent() {
  const d = await postJSON("/api/predict/student", {
    study_hours: +s_hours.value, attendance: +s_att.value, prev_score: +s_prev.value, assignments: +s_asg.value
  });
  document.getElementById("res-student").innerHTML = `<span class="sub">Predicted Result</span><div class="big-val ${d.passed ? '' : 'bad'}">${d.label}</div><small>Pass: ${d.pass_pct}% • Fail: ${d.fail_pct}%</small>`;
}

async function runSpam() {
  const d = await postJSON("/api/predict/spam", { text: sp_text.value });
  document.getElementById("res-spam").innerHTML = `<span class="sub">NLP Classification</span><div class="big-val ${d.is_spam ? 'bad' : ''}">${d.label}</div><small>Spam: ${d.spam_pct}% • Safe: ${d.ham_pct}%</small>`;
}

async function runSentiment() {
  const d = await postJSON("/api/analyze/sentiment", { text: se_text.value });
  document.getElementById("res-sentiment").innerHTML = `<span class="sub">Sentiment Polarity (${d.polarity})</span><div class="big-val ${d.label === 'NEGATIVE' ? 'bad' : ''}">${d.label}</div><small>Positive: ${d.positive_words.join(', ') || 'none'} | Negative: ${d.negative_words.join(', ') || 'none'}</small>`;
}

async function runDigest() {
  const d = await postJSON("/api/automation/digest", {});
  document.getElementById("digestOut").textContent = d.digest;
}
