(() => {
  const channels = [
    { id: 'email', label: 'Email', url: 'mailto:management@jmcbpo.com' },
    { id: 'whatsapp', label: 'WhatsApp', url: 'https://wa.me/919560724026' },
    { id: 'facebook', label: 'Facebook', url: 'https://www.facebook.com/profile.php?id=61597874426392' },
    { id: 'instagram', label: 'Instagram', url: '' },
  ];
  const icons = {
    chat: '<path d="M8 10h8M8 14h5M21 11.5a8.5 8.5 0 0 1-8.5 8.5H5l1.4-3.2A8.5 8.5 0 1 1 21 11.5Z"/>',
    email: '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
    whatsapp: '<path d="M20.5 12a8.5 8.5 0 0 1-12 7.8L4 21l1.2-4.5A8.5 8.5 0 1 1 20.5 12Z"/><path d="M9.2 8.2c.4-.2.9.6 1.1 1.1.2.5-.4.8-.4 1.2 0 .6 1.4 2 2.1 2.2.4.1.8-.6 1.2-.5l1.5.8c.4.2.1 1.3-.8 1.5-2.6.6-5.7-2.5-6-4.6-.1-.7.4-1.5 1.3-1.7Z"/>',
    facebook: '<path d="M14.5 21v-8h3l.5-3h-3.5V8c0-.9.3-1.5 1.7-1.5H18V3h-2.7C12.4 3 11 4.7 11 7.4V10H8v3h3v8"/>',
    instagram: '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
  };
  const icon = id => '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">' + icons[id] + '</svg>';
  const widget = document.createElement('aside');
  widget.className = 'jmc-connect';
  widget.setAttribute('aria-label', 'Connect with JMC');
  widget.hidden = true;
  widget.innerHTML = '<p class="jmc-connect__hint" aria-hidden="true" hidden>Get in touch with JMC</p><section class="jmc-connect__panel" id="jmc-connect-panel" aria-labelledby="jmc-connect-heading" hidden><h2 id="jmc-connect-heading">Connect with JMC</h2><ul></ul></section><button class="jmc-connect__toggle" type="button" aria-controls="jmc-connect-panel" aria-expanded="false">' + icon('chat') + '<span>Connect</span></button>';
  const toggle = widget.querySelector('button');
  const panel = widget.querySelector('section');
  const hint = widget.querySelector('.jmc-connect__hint');
  const list = panel.querySelector('ul');
  const preview = /^(localhost|127\.0\.0\.1)$/.test(location.hostname) && new URLSearchParams(location.search).has('connect-preview');
  for (const channel of channels) {
    if (!channel.url && !preview) continue;
    const entry = document.createElement('li');
    const link = document.createElement(channel.url ? 'a' : 'span');
    link.className = 'jmc-connect__link jmc-connect__link--' + channel.id;
    if (channel.url) {
      link.href = channel.url;
      if (link.protocol === 'https:') { link.target = '_blank'; link.rel = 'noopener noreferrer'; link.setAttribute('aria-label', channel.label + ' (opens in a new tab)'); }
    } else {
      link.classList.add('jmc-connect__link--pending');
      link.setAttribute('aria-disabled', 'true');
    }
    link.innerHTML = icon(channel.id) + '<span></span>';
    link.querySelector('span').textContent = channel.label;
    entry.append(link);
    list.append(entry);
  }
  widget.prepend(toggle);
  document.body.append(widget);
  let hideTimer;
  const hideHint = () => { clearTimeout(hideTimer); hint.hidden = true; };
  const setOpen = open => {
    hideHint();
    toggle.setAttribute('aria-expanded', String(open));
    panel.hidden = !open;
  };
  toggle.addEventListener('click', () => setOpen(panel.hidden));
  widget.addEventListener('focusout', e => { if (!widget.contains(e.relatedTarget) && !panel.hidden) setOpen(false); });
  document.addEventListener('pointerdown', e => { if (!widget.contains(e.target) && !panel.hidden) setOpen(false); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !panel.hidden) {
      e.preventDefault();
      setOpen(false);
      toggle.focus();
    }
  });
  let shownInSession = false;
  try { shownInSession = sessionStorage.getItem('jmc-connect-hint') === '1'; } catch {}
  window.setTimeout(() => {
    widget.hidden = false;
    if (!shownInSession && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
      hint.hidden = false;
      try { sessionStorage.setItem('jmc-connect-hint', '1'); } catch {}
      hideTimer = window.setTimeout(hideHint, 4500);
    }
  }, shownInSession ? 0 : 3200);
})();
