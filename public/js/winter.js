// Holiday fun: tap a tree and it wiggles, greets you and shakes the snow off its branches.
export function initWinter() {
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
