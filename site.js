(() => {
  const enquiry = document.querySelector('.enquiry-form');
  if (enquiry) {
    const submit = enquiry.querySelector('button[type="submit"]');
    const status = enquiry.querySelector('.form-status');
    const endpoint = enquiry.getAttribute('action');
    submit.disabled = false;
    enquiry.addEventListener('submit', async event => {
      event.preventDefault();
      if (submit.disabled || !enquiry.reportValidity()) return;
      const body = Object.fromEntries(new FormData(enquiry));
      submit.disabled = true;
      status.textContent = 'Sending…';
      let allowRetry = false;
      try {
        const response = await fetch(endpoint, {
          method:'POST', headers:{'content-type':'application/json', accept:'application/json'},
          body:JSON.stringify(body), redirect:'error'
        });
        const outcome = await response.json();
        const note = typeof outcome?.message === 'string' ? outcome.message : '';
        if (/activat|confirm.{0,20}email/i.test(note)) {
          status.textContent = 'Email delivery is awaiting activation. You can email JMC directly using the link above.';
        } else if (response.ok && (outcome?.success === true || outcome?.success === 'true')) {
          enquiry.reset();
          status.textContent = 'Thank you. Your enquiry was submitted.';
          allowRetry = true;
        } else {
          status.textContent = 'The form could not send your enquiry. Please use the email link above.';
          allowRetry = response.status === 400 || response.status === 422;
        }
      } catch {
        status.textContent = 'Delivery could not be confirmed. Please use the email link above rather than submitting twice.';
      } finally {
        submit.disabled = !allowRetry;
      }
    });
  }
  const toggle = document.querySelector('.menu');
  const nav = document.getElementById('primary-nav');
  if (!toggle || !nav) return;
  const small = matchMedia('(max-width: 760px)');
  const set = open => {
    toggle.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
  };
  const sync = () => {
    const navHadFocus = nav.contains(document.activeElement);
    const toggleHadFocus = document.activeElement === toggle;
    toggle.hidden = !small.matches;
    nav.classList.toggle('collapsible', small.matches);
    set(false);
    if (small.matches && navHadFocus) toggle.focus();
    if (!small.matches && toggleHadFocus) nav.querySelector('a')?.focus();
  };
  toggle.addEventListener('click', () => set(toggle.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
      set(false);
      toggle.focus();
    }
  });
  small.addEventListener('change', sync);
  sync();
})();
