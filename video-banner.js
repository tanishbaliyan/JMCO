(() => {
 const banner = document.querySelector('.jmc-video');
 if (!banner) return;
 const video = banner.querySelector('video');
 const button = banner.querySelector('button');
 const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
 let visible = false;
 let intentionalPlay = false;
 let intentionalPause = false;
 const updateButton = () => {
    const playing = !video.paused;
    const label = playing ? 'Pause banner video' : 'Play banner video';
    button.setAttribute('aria-label', label);
 };
 const play = () => {
   if (!video.hasAttribute('src')) video.src = video.dataset.src;
   video.play().catch(updateButton);
 };
 const sync = () => {
   const allow = intentionalPlay || (!reducedMotion.matches && !navigator.connection?.saveData);
   if (visible && !document.hidden && !intentionalPause && allow) play();
   else video.pause();
 };
 button.addEventListener('click', () => {
   intentionalPlay = video.paused;
   intentionalPause = !intentionalPlay;
   sync();
 });
 for (const event of ['play','pause']) video.addEventListener(event, updateButton);
 video.addEventListener('error', () => { button.hidden = true; });
 reducedMotion.addEventListener('change', () => { intentionalPlay = false; sync(); });
 document.addEventListener('visibilitychange', sync);
 if ('IntersectionObserver' in window) {
   new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; sync(); }, {threshold:.01}).observe(banner);
 } else { visible = true; sync(); }
 button.hidden = false;
})();
