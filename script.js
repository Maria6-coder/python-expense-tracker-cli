(() => {
  'use strict';
  const STORAGE_KEY = 'taskflow-demo-tasks-v1';
  const categories = ['Study', 'Work', 'Personal', 'Health'];
  const statuses = ['Pending', 'Completed'];
  const starterTasks = [
    { id: 1, title: 'Complete Python functions practice', description: 'Revise functions, parameters and return values.', category: 'Study', status: 'Pending' },
    { id: 2, title: 'Prepare project README', description: 'Write setup steps and project documentation.', category: 'Work', status: 'Completed' },
    { id: 3, title: 'Go for an evening walk', description: 'Take a short break and stay active.', category: 'Health', status: 'Pending' }
  ];
  const $ = id => document.getElementById(id);
  let tasks = loadTasks();
  let activeView = 'all';
  let activeCategory = '';
  let toastTimer;

  function loadTasks() {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored === null) return starterTasks.map(t => ({ ...t }));
      const parsed = JSON.parse(stored);
      if (!Array.isArray(parsed)) return starterTasks.map(t => ({ ...t }));
      return parsed.filter(t => t && Number.isInteger(t.id) && typeof t.title === 'string' && typeof t.description === 'string' && categories.includes(t.category) && statuses.includes(t.status));
    } catch { return starterTasks.map(t => ({ ...t })); }
  }
  function save() { try { localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks)); } catch { showToast('Browser storage is unavailable.'); } }
  function escapeHTML(value) { return String(value).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])); }
  function showToast(message) { const toast = $('toast'); toast.textContent = message; toast.classList.add('show'); clearTimeout(toastTimer); toastTimer = setTimeout(() => toast.classList.remove('show'), 2400); }
  function counts() { return { total: tasks.length, pending: tasks.filter(t => t.status === 'Pending').length, completed: tasks.filter(t => t.status === 'Completed').length }; }
  function render() {
    const c = counts();
    $('totalCount').textContent = c.total; $('pendingCount').textContent = c.pending; $('completedCount').textContent = c.completed;
    $('sideAll').textContent = c.total; $('sidePending').textContent = c.pending; $('sideCompleted').textContent = c.completed;
    const pct = c.total ? Math.round(c.completed / c.total * 100) : 0;
    $('progressPercent').textContent = pct + '%'; $('progressText').textContent = `${pct}% of tasks completed`; $('progressBar').style.width = pct + '%';
    document.querySelectorAll('.side-link[data-view]').forEach(el => el.classList.toggle('active', el.dataset.view === activeView && !activeCategory));
    document.querySelectorAll('.cat-link').forEach(el => el.classList.toggle('active', el.dataset.category === activeCategory));
    let visible = tasks.filter(t => activeCategory ? t.category === activeCategory : activeView === 'pending' ? t.status === 'Pending' : activeView === 'completed' ? t.status === 'Completed' : true);
    const query = $('searchInput').value.trim().toLowerCase();
    if (query) visible = visible.filter(t => String(t.id).includes(query) || t.title.toLowerCase().includes(query));
    const sort = $('sortSelect').value;
    visible.sort((a,b) => sort === 'oldest' ? a.id-b.id : sort === 'az' ? a.title.localeCompare(b.title) : b.id-a.id);
    $('listTitle').textContent = activeCategory || ({ all: 'All tasks', pending: 'Pending tasks', completed: 'Completed tasks' }[activeView]);
    $('listSubtitle').textContent = `${visible.length} ${visible.length === 1 ? 'task' : 'tasks'} shown`;
    $('taskList').innerHTML = visible.map(t => `<article class="task-row"><div class="task-main"><button class="task-check ${t.status === 'Completed' ? 'done' : ''}" data-action="toggle" data-id="${t.id}" aria-label="Mark ${escapeHTML(t.title)} ${t.status === 'Completed' ? 'pending' : 'completed'}">${t.status === 'Completed' ? '✓' : ''}</button><div class="task-info"><b>${escapeHTML(t.title)}</b><p>${escapeHTML(t.description)}</p></div></div><div class="task-meta"><span class="task-id">#${t.id}</span><span class="category-pill">${t.category}</span><span class="status-pill ${t.status.toLowerCase()}">${t.status}</span><div class="task-actions"><button data-action="toggle" data-id="${t.id}" title="Change status">↻</button><button class="delete" data-action="delete" data-id="${t.id}" title="Delete task">×</button></div></div></article>`).join('');
    $('emptyState').classList.toggle('show', visible.length === 0);
    $('taskList').style.display = visible.length ? 'block' : 'none';
  }
  function openModal() { $('taskModal').classList.add('open'); $('taskModal').setAttribute('aria-hidden', 'false'); $('taskTitle').focus(); }
  function closeModal() { $('taskModal').classList.remove('open'); $('taskModal').setAttribute('aria-hidden', 'true'); $('taskForm').reset(); }
  function addTask(event) {
    event.preventDefault();
    const title = $('taskTitle').value.trim(); const description = $('taskDescription').value.trim(); const category = $('taskCategory').value;
    if (!title || !description || !categories.includes(category)) { showToast('Please complete all fields correctly.'); return; }
    const id = tasks.reduce((max, t) => Math.max(max, t.id), 0) + 1;
    tasks.push({ id, title, description, category, status: 'Pending' }); save(); activeView = 'all'; activeCategory = ''; $('searchInput').value = ''; render(); closeModal(); showToast(`Task #${id} added successfully.`);
  }
  $('addTop').addEventListener('click', openModal); $('emptyAdd').addEventListener('click', openModal); $('modalClose').addEventListener('click', closeModal); $('cancelModal').addEventListener('click', closeModal); $('taskForm').addEventListener('submit', addTask);
  $('taskModal').addEventListener('click', e => { if (e.target === $('taskModal')) closeModal(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeModal(); });
  $('taskList').addEventListener('click', e => {
    const button = e.target.closest('button[data-action]'); if (!button) return;
    const id = Number(button.dataset.id); const task = tasks.find(t => t.id === id); if (!task) return;
    if (button.dataset.action === 'toggle') { task.status = task.status === 'Pending' ? 'Completed' : 'Pending'; save(); render(); showToast(`Task #${id} marked ${task.status}.`); }
    if (button.dataset.action === 'delete' && window.confirm(`Delete task #${id}: “${task.title}”?`)) { tasks = tasks.filter(t => t.id !== id); save(); render(); showToast('Task deleted.'); }
  });
  document.querySelectorAll('.side-link[data-view]').forEach(el => el.addEventListener('click', () => { activeView = el.dataset.view; activeCategory = ''; render(); }));
  document.querySelectorAll('.cat-link').forEach(el => el.addEventListener('click', () => { activeCategory = el.dataset.category; activeView = 'all'; render(); }));
  $('searchInput').addEventListener('input', render); $('sortSelect').addEventListener('change', render);
  document.querySelectorAll('[data-copy]').forEach(button => button.addEventListener('click', async () => { try { await navigator.clipboard.writeText(button.dataset.copy); button.textContent = 'Copied'; setTimeout(() => button.textContent = 'Copy', 1300); } catch { showToast('Select and copy the command manually.'); } }));
  $('menuToggle').addEventListener('click', () => $('navLinks').classList.toggle('open'));
  $('navLinks').querySelectorAll('a').forEach(a => a.addEventListener('click', () => $('navLinks').classList.remove('open')));
  $('todayLabel').textContent = new Intl.DateTimeFormat(undefined, { weekday: 'long', month: 'long', day: 'numeric' }).format(new Date()) + ' · Your tasks, all in one place.';
  render();
})();
