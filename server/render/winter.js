// Holiday decorations. The fir and the wreath are images we render ourselves (tools/make_winter.py);
// the twinkling lights, the snow drifts and the ribbon are drawn here. Shown only while the winter season is on.
import { asset, esc } from './util.js';

// Positions on the same 200 x 270 box the tree image is rendered in
const LIGHTS = [[99, 44], [90, 57], [110, 68], [84, 78], [104, 88], [121, 100], [78, 102], [62, 122], [96, 120], [118, 126], [138, 128],
  [84, 136], [112, 148], [132, 148], [66, 150], [48, 170], [98, 172], [146, 176], [72, 188], [120, 186], [174, 196], [42, 190], [90, 210], [158, 214], [66, 214]];

const art = (name, small, big, w, h, sizes, cls) => `<img class="${cls}" src="${asset(`/img/winter/${name}-${small}.webp`)}" srcset="${asset(`/img/winter/${name}-${small}.webp`)} ${small}w, ${asset(`/img/winter/${name}-${big}.webp`)} ${big}w" sizes="${sizes}" width="${w}" height="${h}" alt="" decoding="async" draggable="false">`;

export function tree(cls, greeting) {
  return `<button class="xtree-btn ${cls}-btn" type="button" data-xtree aria-label="${esc(greeting)}"><span class="xtree__hi" aria-live="polite" data-hi="${esc(greeting)}"></span><span class="xtree ${cls}">
  ${art('tree', 360, 640, 640, 864, '(min-width: 1000px) 16vw, 96px', 'xtree__img')}
  <svg class="xtree__lights" viewBox="0 0 200 270" aria-hidden="true">${LIGHTS.map(([x, y], i) => `<g class="xtree__light xtree__light--${i % 3}"><circle class="xtree__glow" cx="${x}" cy="${y}" r="4.6"/><circle class="xtree__bulb" cx="${x}" cy="${y}" r="1.5"/></g>`).join('')}</svg>
</span></button>`;
}

export const wreath = () => `<div class="wreath" data-wreath aria-hidden="true"><span class="wreath__ribbon"></span>${art('wreath', 200, 360, 360, 360, '(min-width: 1000px) 11vw, 80px', 'wreath__img')}</div>`;

export const drift = () => `<svg class="drift" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">
  <path class="drift__back" d="M0 62C160 20 300 66 470 50S760 8 940 40s330 34 500 0v50H0Z"/>
  <path class="drift__front" d="M0 76C190 46 330 86 540 70s290-36 500-12 290 20 400 2v30H0Z"/>
</svg>`;
