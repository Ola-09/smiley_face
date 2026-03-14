// app.js - Cyberpunk dashboard interactions

const toastEl = document.getElementById('toast');

function showToast(message, type = 'success', duration = 3000) {
  if (!toastEl) return;
  toastEl.textContent = message;
  toastEl.className = `toast show ${type}`;
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => {
    toastEl.className = 'toast';
  }, duration);
}

function setActiveTab(tabName) {
  document.querySelectorAll('.tab').forEach(t => {
    t.classList.toggle('active', t.dataset.tab === tabName);
  });
  document.querySelectorAll('.panel').forEach(p => {
    p.classList.toggle('active', p.id === `panel-${tabName}`);
  });
}

function initTabs() {
  document.querySelectorAll('.tab').forEach(tab => {
    tab.addEventListener('click', () => setActiveTab(tab.dataset.tab));
  });
}

function filterVictims() {
  const query = (document.getElementById('search')?.value || '').toLowerCase();
  document.querySelectorAll('#victims-list .card[data-host]').forEach(card => {
    const host = card.dataset.host.toLowerCase();
    const ip = card.dataset.ip.toLowerCase();
    const match = !query || host.includes(query) || ip.includes(query);
    card.style.display = match ? '' : 'none';
  });
}

function postCommand(body) {
  return fetch('/command', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams(body).toString()
  }).then(r => r.json());
}

function globalCommand(action) {
  const confirmText = action === 'activate-all'
    ? 'Activate ALL payloads on all victims?'
    : action === 'kill-all'
      ? 'Kill ALL payloads on all victims?'
      : 'Toggle the kill-switch?';

  if (!confirm(confirmText)) return;

  const payload = { victim_id: 'all', module: 'all' };
  if (action === 'activate-all') payload.action = 'start';
  if (action === 'kill-all') payload.action = 'stop';
  if (action === 'toggle-kill') payload.action = 'toggle';

  postCommand(payload)
    .then(res => showToast(res.status || res.error || 'Command sent', res.error ? 'error' : 'success'))
    .catch(err => showToast(err.message || 'Network error', 'error'));
}

function attachActionHandlers() {
  document.querySelectorAll('[data-action]').forEach(btn => {
    btn.addEventListener('click', () => {
      globalCommand(btn.dataset.action);
    });
  });

  document.querySelectorAll('[data-details]').forEach(btn => {
    btn.addEventListener('click', () => {
      const victimId = btn.dataset.details;
      showToast(`Details view for ${victimId} not implemented yet`, 'error');
    });
  });

  const search = document.getElementById('search');
  if (search) {
    search.addEventListener('input', filterVictims);
  }
}

function init() {
  initTabs();
  attachActionHandlers();
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', init);
} else {
  init();
}
