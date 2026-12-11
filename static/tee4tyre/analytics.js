(() => {
  'use strict';
  const panel = document.getElementById('analytics-consent');
  const preferences = document.getElementById('analytics-preferences');
  if (!panel) return;
  const id = panel.dataset.measurementId;
  if (!/^G-[A-Z0-9]+$/.test(id || '')) return;

  const key = 'tee4tyre.analytics.v1';
  const lifetime = 180 * 24 * 60 * 60 * 1000;
  let choice = null;
  let started = false;
  let openedFromFooter = false;
  const denied = {
    analytics_storage: 'denied', ad_storage: 'denied',
    ad_user_data: 'denied', ad_personalization: 'denied'
  };
  window['ga-disable-' + id] = true;

  function readChoice() {
    try {
      const saved = JSON.parse(localStorage.getItem(key));
      if (saved && saved.expires > Date.now() &&
        ['accept', 'reject'].includes(saved.choice)) return saved.choice;
    } catch (_) { /* Storage can be unavailable. Default to no consent. */ }
    return null;
  }
  function saveChoice(value) {
    try {
      localStorage.setItem(key, JSON.stringify({ choice: value, expires: Date.now() + lifetime }));
    } catch (_) { /* Choice still applies for this page. */ }
  }
  function removeAnalyticsCookies() {
    const host = location.hostname;
    const domains = ['', host, '.' + host];
    if (host === 'tee4tyre.com' || host.endsWith('.tee4tyre.com')) {
      domains.push('tee4tyre.com', '.tee4tyre.com');
    }
    document.cookie.split(';').forEach(entry => {
      const name = entry.split('=')[0].trim();
      if (name !== '_ga' && !name.startsWith('_ga_')) return;
      for (const domain of domains) {
        document.cookie = name + '=; Max-Age=0; path=/' + (domain ? '; domain=' + domain : '');
      }
    });
  }
  function cleanReferrer() {
    try { const u = new URL(document.referrer); return u.origin + u.pathname; }
    catch (_) { return ''; }
  }
  function startAnalytics() {
    if (started || choice !== 'accept') return;
    started = true;
    window['ga-disable-' + id] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('consent', 'default', denied);
    window.gtag('consent', 'update', { ...denied, analytics_storage: 'granted' });
    window.gtag('js', new Date());
    window.gtag('config', id, {
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
      cookie_expires: 15552000,
      cookie_update: false,
      page_location: location.origin + location.pathname,
      page_referrer: cleanReferrer()
    });
    const tag = document.createElement('script');
    tag.async = true;
    tag.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id);
    document.head.appendChild(tag);
  }
  function closePanel() {
    panel.hidden = true;
    if (openedFromFooter && preferences) preferences.focus();
    openedFromFooter = false;
  }
  function applyChoice(value) {
    choice = value;
    saveChoice(value);
    closePanel();
    if (value === 'accept') { startAnalytics(); return; }
    window['ga-disable-' + id] = true;
    removeAnalyticsCookies();
    if (started) location.reload();
  }
  function eventFor(destination) {
    if (/^tel:/i.test(destination)) return 'phone_click';
    try {
      const url = new URL(destination, location.href);
      if (url.protocol === 'whatsapp:' ||
        (url.protocol === 'https:' && ['wa.me', 'api.whatsapp.com', 'web.whatsapp.com', 'whatsapp.com', 'www.whatsapp.com'].includes(url.hostname))) return 'whatsapp_click';
    } catch (_) { /* Not a supported contact link. */ }
    return null;
  }


  document.addEventListener('tee4tyre:contact', event => {
    if (choice !== 'accept' || !started || !window.gtag) return;

    const name = event.detail;

    if (name === 'phone_click' || name === 'whatsapp_click') {
      window.gtag('event', name, { send_to: id });
    }
  });

  // Count link activation, not a completed call or sent WhatsApp message.
  document.addEventListener('click', event => {
    if (choice !== 'accept' || !started || !window.gtag) return;
    const anchor = event.target.closest?.('a[href]');
    if (!anchor) return;
    const name = eventFor(anchor.getAttribute('href'));
    if (name) window.gtag('event', name, { send_to: id });
  }, true);
  panel.querySelectorAll('[data-analytics-choice]').forEach(button => {
    button.addEventListener('click', () => applyChoice(button.dataset.analyticsChoice));
  });
  if (preferences) {
    preferences.hidden = false;
    preferences.addEventListener('click', () => {
      openedFromFooter = true;
      panel.hidden = false;
      document.getElementById('analytics-consent-title').focus();
    });
  }
  choice = readChoice();
  if (choice === 'accept') startAnalytics();
  else {
    removeAnalyticsCookies();
    if (choice === null) panel.hidden = false;
  }
  window.addEventListener('storage', event => {
    if (event.key !== key && event.key !== null) return;
    if (readChoice() === choice) return;
    window['ga-disable-' + id] = true;
    if (readChoice() !== 'accept') removeAnalyticsCookies();
    location.reload();
  });
})();
