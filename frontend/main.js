let sessionId = null;

const topicInput = document.getElementById('topicInput');
const nameInput = document.getElementById('nameInput');
const startBtn = document.getElementById('startBtn');
const chatWindow = document.getElementById('chatWindow');
const utterance = document.getElementById('utterance');
const sendBtn = document.getElementById('sendBtn');
const traceDiv = document.getElementById('trace');
const fallaciesUl = document.getElementById('fallacies');
const summaryBtn = document.getElementById('summaryBtn');
const summaryDiv = document.getElementById('summary');

function addMessage(role, text) {
  const wrap = document.createElement('div');
  wrap.className = `message ${role}`;
  const bubble = document.createElement('div');
  bubble.className = 'bubble';
  bubble.textContent = text;
  wrap.appendChild(bubble);
  chatWindow.appendChild(wrap);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

function renderTrace(trace) {
  traceDiv.innerHTML = '';
  if (!trace) return;
  const sections = [
    ['Topic', trace.topic],
    ['Claims', (trace.student_claims || []).join(' | ') || '—'],
    ['Unstated assumptions', (trace.unstated_assumptions || []).join(' | ') || '—'],
    ['Contradictions', (trace.contradictions || []).join(' | ') || '—'],
    ['Intervention points', (trace.intervention_points || []).join('\n') || '—'],
  ];
  for (const [label, value] of sections) {
    const div = document.createElement('div');
    div.className = 'kv';
    const strong = document.createElement('strong');
    strong.textContent = label + ': ';
    div.appendChild(strong);
    const span = document.createElement('span');
    span.textContent = value;
    div.appendChild(span);
    traceDiv.appendChild(div);
  }
}

function renderFallacies(list) {
  fallaciesUl.innerHTML = '';
  for (const f of list || []) {
    const li = document.createElement('li');
    li.textContent = f;
    fallaciesUl.appendChild(li);
  }
  if (!list || list.length === 0) {
    const li = document.createElement('li');
    li.textContent = 'None detected';
    fallaciesUl.appendChild(li);
  }
}

async function startSession() {
  const topic = topicInput.value.trim() || 'What is justice?';
  const student_name = nameInput.value.trim() || undefined;
  startBtn.disabled = true;
  try {
    const res = await fetch('/api/session/start', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic, student_name })
    });
    if (!res.ok) throw new Error('Failed to start');
    const data = await res.json();
    sessionId = data.session_id;
    chatWindow.innerHTML = '';
    addMessage('tutor', data.opening_question || 'What would be a precise definition to begin with?');
    if (data.reasoning_trace) {
      renderTrace(data.reasoning_trace);
      renderFallacies([]);
    }
  } catch (e) {
    alert('Error starting session: ' + e.message);
  } finally {
    startBtn.disabled = false;
  }
}

async function sendTurn() {
  if (!sessionId) {
    alert('Start a session first.');
    return;
  }
  const text = utterance.value.trim();
  if (!text) return;
  utterance.value = '';
  addMessage('student', text);
  sendBtn.disabled = true;
  try {
    const res = await fetch('/api/turn', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId, student_utterance: text })
    });
    if (!res.ok) throw new Error('Turn failed');
    const data = await res.json();
    addMessage('tutor', data.tutor_question);
    renderTrace(data.reasoning_trace);
    renderFallacies(data.fallacies);
  } catch (e) {
    alert('Error: ' + e.message);
  } finally {
    sendBtn.disabled = false;
  }
}

async function summarize() {
  if (!sessionId) return;
  summaryBtn.disabled = true;
  try {
    const res = await fetch(`/api/summary/${sessionId}`);
    if (!res.ok) throw new Error('Summary failed');
    const data = await res.json();
    const s = data.summary;
    const lines = [];
    lines.push(`Topic: ${s.topic}`);
    lines.push('Thesis evolution:');
    for (const t of s.thesis_evolution) lines.push(' - ' + t);
    lines.push('Key interventions:');
    for (const k of s.key_interventions) lines.push(' - ' + k);
    lines.push('Fallacy patterns:');
    const fp = s.fallacy_patterns || {};
    for (const key of Object.keys(fp)) lines.push(` - ${key}: ${fp[key]}`);
    if (Object.keys(fp).length === 0) lines.push(' - None');
    lines.push('Suggestions:');
    for (const g of s.suggestions) lines.push(' - ' + g);
    summaryDiv.textContent = lines.join('\n');
  } catch (e) {
    alert('Error: ' + e.message);
  } finally {
    summaryBtn.disabled = false;
  }
}

startBtn.addEventListener('click', startSession);
sendBtn.addEventListener('click', sendTurn);
summaryBtn.addEventListener('click', summarize);
