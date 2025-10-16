const apiBase = "/api";

const state = {
  sessionId: null,
  topic: "What is justice?",
  history: [], // {role: 'student'|'tutor', content}
};

const els = {
  messages: document.getElementById("messages"),
  input: document.getElementById("input"),
  send: document.getElementById("send"),
  topic: document.getElementById("topic"),
  newSession: document.getElementById("newSession"),
  trace: document.getElementById("trace"),
  summarize: document.getElementById("summarize"),
  summary: document.getElementById("summary"),
};

function renderMessage(role, content) {
  const div = document.createElement("div");
  div.className = `msg ${role}`;
  div.textContent = content;
  els.messages.appendChild(div);
  els.messages.scrollTop = els.messages.scrollHeight;
}

function renderTrace(trace) {
  els.trace.innerHTML = "";
  const sections = [
    ["Claims", trace.claims],
    ["Premises", trace.premises],
    ["Conclusions", trace.conclusions],
    ["Unstated Assumptions", trace.unstated_assumptions],
    ["Contradictions", trace.contradictions],
    ["Ambiguities", trace.ambiguities],
  ];
  for (const [title, items] of sections) {
    const container = document.createElement("div");
    container.className = "trace-section";
    const h = document.createElement("h4");
    h.textContent = title;
    container.appendChild(h);
    const ul = document.createElement("ul");
    for (const it of items || []) {
      const li = document.createElement("li");
      li.textContent = it;
      ul.appendChild(li);
    }
    container.appendChild(ul);
    els.trace.appendChild(container);
  }
}

function renderSummary({ highlights, growth_areas, recommendations }) {
  const parts = [
    ["Highlights", highlights],
    ["Growth Areas", growth_areas],
    ["Recommendations", recommendations],
  ];
  els.summary.innerHTML = "";
  for (const [title, items] of parts) {
    const section = document.createElement("div");
    const h = document.createElement("h4");
    h.textContent = title;
    section.appendChild(h);
    const ul = document.createElement("ul");
    for (const it of items || []) {
      const li = document.createElement("li");
      li.textContent = it;
      ul.appendChild(li);
    }
    section.appendChild(ul);
    els.summary.appendChild(section);
  }
}

async function sendTurn() {
  const content = els.input.value.trim();
  if (!content) return;
  els.input.value = "";
  renderMessage("student", content);
  state.history.push({ role: "student", content });

  const payload = {
    session_id: state.sessionId,
    topic: els.topic.value || state.topic,
    student_message: content,
    history: state.history,
  };

  els.send.disabled = true;
  try {
    const res = await fetch(`${apiBase}/dialogue/turn`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    state.sessionId = data.session_id;
    renderMessage("tutor", data.tutor_question);
    state.history.push({ role: "tutor", content: data.tutor_question });
    renderTrace(data.trace);
  } catch (e) {
    renderMessage("tutor", "Sorry, I had trouble formulating a question.");
  } finally {
    els.send.disabled = false;
  }
}

async function summarize() {
  if (!state.sessionId || state.history.length === 0) return;
  const payload = {
    session_id: state.sessionId,
    topic: els.topic.value || state.topic,
    history: state.history,
  };
  try {
    const res = await fetch(`${apiBase}/dialogue/summary`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    renderSummary(data);
  } catch (e) {
    console.error(e);
  }
}

els.send.addEventListener("click", sendTurn);
els.input.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) {
    sendTurn();
  }
});
els.newSession.addEventListener("click", () => {
  state.sessionId = null;
  state.history = [];
  els.messages.innerHTML = "";
  els.trace.innerHTML = "";
  els.summary.innerHTML = "";
});
els.summarize.addEventListener("click", summarize);
