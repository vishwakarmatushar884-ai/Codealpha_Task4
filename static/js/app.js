// ConnectHub Main App JS

const API_BASE = '/api';

// Auth helpers
const Auth = {
  getTokens() {
    return {
      access: localStorage.getItem('access_token'),
      refresh: localStorage.getItem('refresh_token'),
    };
  },
  getUser() {
    try {
      return JSON.parse(localStorage.getItem('user') || 'null');
    } catch { return null; }
  },
  setTokens(tokens) {
    localStorage.setItem('access_token', tokens.access);
    localStorage.setItem('refresh_token', tokens.refresh);
  },
  setUser(user) {
    localStorage.setItem('user', JSON.stringify(user));
  },
  clear() {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user');
  },
  isLoggedIn() {
    return !!this.getTokens().access;
  },
};

// API helpers
const api = {
  async request(method, endpoint, data = null, isFormData = false) {
    const tokens = Auth.getTokens();
    const headers = {};
    if (tokens.access) headers['Authorization'] = `Bearer ${tokens.access}`;
    if (!isFormData) headers['Content-Type'] = 'application/json';

    const opts = { method, headers };
    if (data) opts.body = isFormData ? data : JSON.stringify(data);

    let res = await fetch(`${API_BASE}${endpoint}`, opts);

    if (res.status === 401 && tokens.refresh) {
      const refreshRes = await fetch(`${API_BASE}/auth/token/refresh/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ refresh: tokens.refresh }),
      });
      if (refreshRes.ok) {
        const data = await refreshRes.json();
        Auth.setTokens({ access: data.access, refresh: tokens.refresh });
        headers['Authorization'] = `Bearer ${data.access}`;
        res = await fetch(`${API_BASE}${endpoint}`, { ...opts, headers });
      } else {
        Auth.clear();
        window.location.href = '/login/';
        return;
      }
    }
    return res;
  },
  get: (endpoint) => api.request('GET', endpoint),
  post: (endpoint, data) => api.request('POST', endpoint, data),
  put: (endpoint, data) => api.request('PUT', endpoint, data),
  patch: (endpoint, data) => api.request('PATCH', endpoint, data),
  delete: (endpoint) => api.request('DELETE', endpoint),
  upload: (endpoint, formData) => api.request('POST', endpoint, formData, true),
};

// Toast notifications
const toast = {
  container: null,
  init() {
    this.container = document.getElementById('toast-container');
    if (!this.container) {
      this.container = document.createElement('div');
      this.container.id = 'toast-container';
      this.container.className = 'toast-container';
      document.body.appendChild(this.container);
    }
  },
  show(message, type = 'info', duration = 4000) {
    this.init();
    const icons = { success: '✓', error: '✕', info: 'ℹ', warning: '⚠' };
    const t = document.createElement('div');
    t.className = `toast ${type}`;
    t.innerHTML = `<span>${icons[type] || icons.info}</span><span>${message}</span>`;
    this.container.appendChild(t);
    setTimeout(() => { t.style.opacity = '0'; t.style.transform = 'translateX(100%)'; setTimeout(() => t.remove(), 300); }, duration);
  },
  success: (m) => toast.show(m, 'success'),
  error: (m) => toast.show(m, 'error'),
  info: (m) => toast.show(m, 'info'),
};

// Sidebar user info
function initSidebar() {
  const user = Auth.getUser();
  if (!user) return;
  const nameEl = document.getElementById('sidebar-username');
  const avatarEl = document.getElementById('sidebar-avatar');
  if (nameEl) nameEl.textContent = user.username;
  if (avatarEl) {
    if (user.profile_picture) {
      avatarEl.innerHTML = `<img src="${user.profile_picture}" alt="">`;
    } else {
      avatarEl.textContent = user.username.charAt(0).toUpperCase();
    }
  }
}

// Guard: redirect to login if not authenticated
function requireAuth() {
  if (!Auth.isLoggedIn()) {
    window.location.href = '/login/';
    return false;
  }
  return true;
}

// Format date
function formatDate(dateStr) {
  const d = new Date(dateStr);
  return d.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' });
}
function formatTime(dateStr) {
  const d = new Date(dateStr);
  return d.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
}
function formatDateTime(dateStr) {
  return `${formatDate(dateStr)} at ${formatTime(dateStr)}`;
}
function formatFileSize(bytes) {
  if (bytes < 1024) return bytes + ' B';
  if (bytes < 1024*1024) return (bytes/1024).toFixed(1) + ' KB';
  return (bytes/(1024*1024)).toFixed(1) + ' MB';
}
function getFileIcon(type) {
  const icons = { '.pdf': '📄', '.docx': '📝', '.pptx': '📊', '.xlsx': '📈', '.zip': '📦', '.png': '🖼', '.jpg': '🖼', '.jpeg': '🖼', '.gif': '🖼' };
  return icons[type] || '📎';
}

// Copy to clipboard
async function copyToClipboard(text) {
  try {
    await navigator.clipboard.writeText(text);
    toast.success('Copied to clipboard!');
  } catch {
    const ta = document.createElement('textarea');
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    ta.remove();
    toast.success('Copied!');
  }
}

// Modal helpers
function openModal(id) { document.getElementById(id)?.classList.add('active'); }
function closeModal(id) { document.getElementById(id)?.classList.remove('active'); }

window.Auth = Auth;
window.api = api;
window.toast = toast;
window.initSidebar = initSidebar;
window.requireAuth = requireAuth;
window.formatDate = formatDate;
window.formatTime = formatTime;
window.formatDateTime = formatDateTime;
window.formatFileSize = formatFileSize;
window.getFileIcon = getFileIcon;
window.copyToClipboard = copyToClipboard;
window.openModal = openModal;
window.closeModal = closeModal;
