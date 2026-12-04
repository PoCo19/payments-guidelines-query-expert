"use strict";

const runtimeElement = id => document.getElementById(id);
const formatMilliseconds = ms => ms == null ? '—' : ms >= 1000 ? (ms / 1000).toFixed(1) + ' s' : ms + ' ms';
const formatStatus = value => value.replaceAll('_', ' ');
const submittedAt = value => value && 'Submitted ' + new Date(value).toLocaleString();

function metrics(id, entries) {
  runtimeElement(id).replaceChildren(...entries.map(([label, value]) => {
    const group = document.createElement('div');
    const term = document.createElement('dt');
    const detail = document.createElement('dd');
    term.textContent = label;
    detail.textContent = value;
    group.append(term, detail);
    return group;
  }));
}

function runList(id, runs, empty) {
  const rows = runs.map(({url, title, details}) => {
    const row = document.createElement('li');
    const link = document.createElement('a');
    link.href = url;
    link.textContent = title;
    row.append(link, ' · ' + details.join(' · '));
    return row;
  });
  if (!rows.length) {
    const row = document.createElement('li');
    row.textContent = empty;
    rows.push(row);
  }
  runtimeElement(id).replaceChildren(...rows);
}

async function loadRuntime(path, statusId, render) {
  try {
    const response = await fetch(path, {cache: 'no-store', signal: AbortSignal.timeout(8000)});
    if (!response.ok) throw new Error('Runtime request failed');
    render(await response.json());
  } catch {
    runtimeElement(statusId).textContent = 'Could not refresh. Retrying while this page is visible.';
  }
}

function renderBriefRuntime({totals, recent, latency, updated}) {
  metrics('runtime-totals', [
    ['Started', totals.started], ['Running', totals.running], ['Ready for review', totals.completed],
    ['Held', totals.held], ['Failed', totals.failed], ['Recorded model attempts', totals.model_attempts],
    ['Completed model calls', totals.model_completed], ['p50 latency', formatMilliseconds(latency.p50_ms)],
    ['p95 latency', formatMilliseconds(latency.p95_ms)]
  ]);
  runList('runtime-runs', recent.map(run => ({
    url: '/work?kind=impact&id=' + encodeURIComponent(run.item_id),
    title: run.id.slice(0, 8),
    details: [formatStatus(run.status), run.reason && formatStatus(run.reason), formatMilliseconds(run.latency_ms), submittedAt(run.started)].filter(Boolean)
  })), 'No recorded change-brief runs yet.');
  runtimeElement('brief-runtime-status').textContent =
    'Refreshed ' + new Date(updated).toLocaleTimeString() + ' · Latency sample: ' + latency.samples + ' finished runs.';
}

function renderQuestionRuntime({totals, recent}) {
  metrics('question-runtime-totals', [
    ['Started', totals.started], ['Running', totals.running],
    ['Completed', totals.completed], ['Failed', totals.failed]
  ]);
  runList('question-runtime-runs', recent.map(run => ({
    url: '/?view=explore&conversation=' + encodeURIComponent(run.thread) + '#turn-' + encodeURIComponent(run.id),
    title: run.title,
    details: [
      'Turn ' + run.ordinal, run.attempt > 1 && 'Repeat attempt ' + run.attempt,
      formatStatus(run.outcome || run.status), run.provider,
      formatMilliseconds(run.seconds == null ? null : Math.round(run.seconds * 1000)),
      submittedAt(run.started)
    ].filter(Boolean)
  })), 'No saved question turns yet.');
  runtimeElement('question-runtime-status').textContent = 'Refreshed ' + new Date().toLocaleTimeString();
}

const runtimeNavigation = runtimeElement('product-navigation').querySelector('[data-area="runtime"]');
runtimeNavigation.classList.add('active');
runtimeNavigation.setAttribute('aria-current', 'page');

let timer;
let refreshing = false;
async function refreshRuntime() {
  if (refreshing || document.hidden) return;
  refreshing = true;
  try {
    await Promise.all([
      loadRuntime('/api/change-brief-runtime', 'brief-runtime-status', renderBriefRuntime),
      loadRuntime('/api/question-runtime', 'question-runtime-status', renderQuestionRuntime)
    ]);
  } finally {
    refreshing = false;
    if (!document.hidden) timer = setTimeout(refreshRuntime, 3000);
  }
}
document.addEventListener('visibilitychange', () => {
  clearTimeout(timer);
  if (!document.hidden) refreshRuntime();
});
refreshRuntime();
