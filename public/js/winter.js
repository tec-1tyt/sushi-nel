// Holiday fun: tap a tree and it wiggles, greets you and shakes the snow off its branches.
export function initWinter() {
  swingWreath(document.querySelector('[data-wreath]'));
  document.querySelectorAll('[data-xtree]').forEach((tree) => {
    let timer;
    tree.addEventListener('click', () => {
      const hi = tree.querySelector('.xtree__hi');
      hi.textContent = hi.dataset.hi;
      tree.classList.remove('is-party');
      void tree.offsetWidth; // restart the animation on a second tap
      tree.classList.add('is-party');
      if (!document.documentElement.classList.contains('rm')) {
        for (let i = 0; i < 18; i++) {
          const flake = document.createElement('i');
          flake.className = 'xflake';
          flake.textContent = '❄';
          flake.style.left = `${10 + Math.random() * 80}%`;
          flake.style.top = `${15 + Math.random() * 55}%`;
          flake.style.setProperty('--dx', `${(Math.random() - 0.5) * 90}px`);
          flake.style.animationDelay = `${Math.random() * 0.4}s`;
          tree.appendChild(flake);
          setTimeout(() => flake.remove(), 2200);
        }
      }
      clearTimeout(timer);
      timer = setTimeout(() => { tree.classList.remove('is-party'); hi.textContent = ''; }, 3200);
    });
  });
}

// The wreath hangs on its ribbon like a pendulum: the mouse or a finger pushes it, scrolling rocks it,
// and a light breeze keeps it barely moving. It only animates while it is on screen.
function swingWreath(el) {
  if (!el || document.documentElement.classList.contains('rm')) return;
  let angle = 0;      // degrees
  let speed = 0;      // degrees per frame
  let visible = true;
  let frame = 0;
  let lastY = scrollY;
  let lastX = null;
  const push = (v) => { speed = Math.max(-2.4, Math.min(2.4, speed + v)); };

  const tick = (now) => {
    const breeze = Math.sin(now / 1300) * 1.6;
    speed += (breeze - angle) * 0.0065;   // gravity pulls back towards rest
    speed *= 0.982;                       // air slows it down
    angle = Math.max(-28, Math.min(28, angle + speed));
    el.style.transform = `rotate(${angle.toFixed(2)}deg)`;
    frame = visible && !document.hidden ? requestAnimationFrame(tick) : 0;
  };
  const wake = () => { if (!frame && visible && !document.hidden) frame = requestAnimationFrame(tick); };

  // A pointer passing through (or near) the wreath drags it along
  addEventListener('pointermove', (e) => {
    const dx = lastX === null ? 0 : e.clientX - lastX;
    lastX = e.clientX;
    if (!visible || !dx) return;
    const r = el.querySelector('img').getBoundingClientRect();
    const d = Math.hypot(e.clientX - (r.left + r.width / 2), e.clientY - (r.top + r.height / 2));
    if (d < r.width) push(-dx * 0.02 * (1 - d / r.width));
  }, { passive: true });
  addEventListener('pointerdown', (e) => {
    lastX = e.clientX;
    const r = el.querySelector('img').getBoundingClientRect();
    if (e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom) push(e.clientX < r.left + r.width / 2 ? -1.6 : 1.6);
  }, { passive: true });
  addEventListener('scroll', () => {
    const dy = scrollY - lastY;
    lastY = scrollY;
    push(Math.max(-60, Math.min(60, dy)) * 0.012);
    wake();
  }, { passive: true });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; wake(); }).observe(el);
  }
  document.addEventListener('visibilitychange', wake);
  wake();
}
