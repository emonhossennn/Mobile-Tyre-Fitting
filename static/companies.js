(() => {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('[data-company-carousel]').forEach(root => {
    const viewport = root.querySelector('.company-viewport');
    const track = root.querySelector('.company-track');
    const original = track.querySelector('.company-list');
    const controls = root.querySelector('.company-controls');
    const toggle = root.querySelector('[data-toggle]');
    const duration = Number(root.dataset.duration) || 25000;
    let width = 0, position = 0, playing = !reduced.matches, hovering = false, focused = false, looping = false, last = 0;
    function sync() {
      toggle.textContent = playing ? 'Pause' : 'Play';
      toggle.setAttribute('aria-label', playing ? 'Pause automatic sliding' : 'Play automatic sliding');
    }
    function setPlaying(value) { playing = value; sync(); }
    function setup() {
      track.querySelectorAll('[data-clone]').forEach(el => el.remove());
      width = original.getBoundingClientRect().width;
      looping = width > viewport.clientWidth + 2;
      controls.hidden = !looping;
      root.classList.toggle('is-looping', looping);
      if (!looping) { position = 0; viewport.scrollLeft = 0; return; }
      for (let i = 0; i < 2; i++) {
        const copy = original.cloneNode(true);
        copy.dataset.clone = 'true'; copy.setAttribute('aria-hidden', 'true');
        copy.querySelectorAll('img').forEach(img => { img.alt = ''; });
        track.append(copy);
      }
      position = width; viewport.scrollLeft = position;
    }
    function normalize(value) {
      while (value < width * 0.5) value += width;
      while (value >= width * 1.5) value -= width;
      return value;
    }
    function move(dir) {
      if (!looping) return;
      setPlaying(false);
      const step = original.firstElementChild.getBoundingClientRect().width + 14;
      position = normalize(viewport.scrollLeft + dir * step);
      viewport.scrollLeft = position;
    }
    root.querySelector('[data-prev]').addEventListener('click', () => move(-1));
    root.querySelector('[data-next]').addEventListener('click', () => move(1));
    toggle.addEventListener('click', () => { position = viewport.scrollLeft; setPlaying(!playing); });
    viewport.addEventListener('pointerdown', () => setPlaying(false));
    viewport.addEventListener('touchstart', () => setPlaying(false), { passive: true });
    viewport.addEventListener('wheel', () => setPlaying(false), { passive: true });
    viewport.addEventListener('keydown', e => { if (['ArrowLeft', 'ArrowRight', 'Home', 'End', 'PageUp', 'PageDown'].includes(e.key)) setPlaying(false); });
    root.addEventListener('mouseenter', () => { hovering = true; });
    root.addEventListener('mouseleave', () => { hovering = false; });
    viewport.addEventListener('focusin', () => { focused = true; });
    viewport.addEventListener('focusout', () => { focused = false; });
    viewport.addEventListener('scroll', () => { if (!playing || hovering || focused) position = viewport.scrollLeft; }, { passive: true });
    reduced.addEventListener('change', e => { if (e.matches) setPlaying(false); });
    function frame(now) {
      const dt = last ? Math.min(now - last, 80) : 0; last = now;
      if (looping && playing && !hovering && !focused && !document.hidden) {
        position = normalize(position - width * dt / duration);
        viewport.scrollLeft = position;
      }
      requestAnimationFrame(frame);
    }
    setup(); sync(); new ResizeObserver(setup).observe(viewport); requestAnimationFrame(frame);
  });
})();
