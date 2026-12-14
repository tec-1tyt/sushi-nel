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

// The wreath hangs on its ribbon like a pendulum. It swings after the cursor or a finger, is rocked by
// scrolling, and a light breeze keeps it barely moving. It only animates while it is on screen.
function swingWreath(el) {
  if (!el || document.documentElement.classList.contains('rm')) return;
  const MAX = 28;     // degrees
  let angle = 0;
  let speed = 0;      // degrees per frame
  let follow = null;  // angle that points at the cursor, while it is close
  let visible = true;
  let frame = 0;
  let lastY = scrollY;
  let lastX = null;
  const clamp = (v, m) => Math.max(-m, Math.min(m, v));
  const push = (v) => { speed = clamp(speed + v, 2.6); };

  const tick = (now) => {
    const rest = follow === null ? Math.sin(now / 1300) * 1.8 : follow;
    speed += (rest - angle) * (follow === null ? 0.0065 : 0.016);
    speed *= follow === null ? 0.982 : 0.93;   // settles on the cursor, swings freely after it leaves
    angle = clamp(angle + speed, MAX);
    el.style.transform = `rotate(${angle.toFixed(2)}deg)`;
    frame = visible && !document.hidden ? requestAnimationFrame(tick) : 0;
  };
  const wake = () => { if (!frame && visible && !document.hidden) frame = requestAnimationFrame(tick); };

  const aim = (e) => {
    const dx = lastX === null ? 0 : e.clientX - lastX;
    lastX = e.clientX;
    if (!visible) return;
    // Where the ribbon is tied, and where the wreath hangs when at rest
    const host = el.offsetParent.getBoundingClientRect();
    const px = host.left + el.offsetLeft + el.offsetWidth / 2;
    const py = host.top + el.offsetTop;
    const length = el.offsetHeight - el.offsetWidth / 2;
    const reach = Math.max(170, el.offsetWidth * 1.7);
    if (Math.hypot(e.clientX - px, e.clientY - (py + length)) < reach) {
      follow = clamp((-Math.atan2(e.clientX - px, Math.max(60, e.clientY - py)) * 180) / Math.PI, 24);
      push(-dx * 0.035);
      wake();
    } else {
      follow = null;
    }
  };
  const release = () => { follow = null; lastX = null; };
  addEventListener('pointermove', aim, { passive: true });
  addEventListener('pointerdown', (e) => { lastX = e.clientX; aim(e); }, { passive: true });
  addEventListener('pointerup', (e) => { if (e.pointerType !== 'mouse') release(); }, { passive: true });
  addEventListener('pointercancel', release, { passive: true });
  document.documentElement.addEventListener('pointerleave', release);
  addEventListener('scroll', () => {
    const dy = scrollY - lastY;
    lastY = scrollY;
    push(clamp(dy, 60) * 0.012);
    wake();
  }, { passive: true });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; wake(); }).observe(el);
  }
  document.addEventListener('visibilitychange', wake);
  wake();
}
