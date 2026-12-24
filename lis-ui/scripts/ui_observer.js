(() => {
  if (window.__lisUiProbe) return;
  const state = window.__lisUiProbe = {
    startedAt: new Date().toISOString(), beats: 0, lastBeatAt: null,
    buttonEvents: [], errors: []
  };
  const keep = (list, event) => { list.push(event); if (list.length > 120) list.shift(); };
  const lastStates = new WeakMap();
  const record = element => {
    if (!element.matches?.('input[type=button],input[type=submit],button')) return;
    const detail = {
      id: element.id, name: element.name,
      text: element.value || element.textContent?.trim().slice(0,80),
      disabled: !!element.disabled, connected: element.isConnected,
      remaining: element.getAttribute('afterclicktime'),
      interval: element.getAttribute('intervaltimer'), timeout: element.getAttribute('afterclicktimer')
    };
    const fingerprint = JSON.stringify(detail);
    if (lastStates.get(element) === fingerprint) return;
    lastStates.set(element, fingerprint);
    keep(state.buttonEvents, {at: new Date().toISOString(), ...detail});
  };
  new MutationObserver(records => {
    for (const recordItem of records) record(recordItem.target);
  }).observe(document, {subtree:true, attributes:true,
    attributeFilter:['disabled','afterclicktime','intervaltimer','afterclicktimer']});
  window.addEventListener('error', event => keep(state.errors, {
    at: new Date().toISOString(), message: event.message,
    stack: event.error?.stack || '', source: event.filename, line: event.lineno
  }));
  window.addEventListener('unhandledrejection', event => keep(state.errors, {
    at: new Date().toISOString(), message: String(event.reason?.message || event.reason),
    stack: event.reason?.stack || ''
  }));
  setInterval(() => {
    state.beats++; state.lastBeatAt = new Date().toISOString();
  }, 1000);
})();
