// Holiday drawings: our own Christmas tree and snow drift, drawn in SVG. Shown only while the winter season is on.

// Each tier: a jagged spruce skirt with snow resting on its edge
const TIERS = [
  { y: 34, w: 40, h: 54 },
  { y: 66, w: 58, h: 60 },
  { y: 102, w: 74, h: 66 },
  { y: 140, w: 90, h: 72 },
];

function skirt({ y, w, h }) {
  const b = y + h;
  return `M100 ${y - 12}C${100 + w * 0.3} ${y + h * 0.4} ${100 + w * 0.65} ${y + h * 0.72} ${100 + w} ${b}`
    + `q${-w * 0.2} ${-4} ${-w * 0.34} ${8}q${-w * 0.14} ${-12} ${-w * 0.33} ${1}q${-w * 0.17} ${-11} ${-w * 0.33} ${3}`
    + `q${-w * 0.17} ${-14} ${-w * 0.33} ${-3}q${-w * 0.19} ${-13} ${-w * 0.33} ${-1}q${-w * 0.2} ${-12} ${-w * 0.34} ${-8}`
    + `C${100 - w * 0.65} ${y + h * 0.72} ${100 - w * 0.3} ${y + h * 0.4} 100 ${y - 12}Z`;
}

const snowEdge = ({ y, w, h }) => `M${100 - w} ${y + h}q${w * 0.2} ${-13} ${w * 0.38} ${-7}q${w * 0.1} ${9} ${w * 0.26} ${-1}q${w * 0.18} ${-9} ${w * 0.36} ${-1}q${w * 0.14} ${10} ${w * 0.3} ${1}q${w * 0.3} ${-10} ${w * 0.7} ${8}`;

const BALLS = [[86, 66, '#d8322a'], [116, 82, '#e8a928'], [72, 112, '#3f8fd0'], [108, 120, '#d8322a'], [134, 132, '#f2f7ff'],
  [62, 164, '#e8a928'], [96, 158, '#f2f7ff'], [128, 172, '#d8322a'], [46, 196, '#3f8fd0'], [90, 198, '#d8322a'], [150, 194, '#e8a928'], [120, 204, '#3f8fd0']];
const LIGHTS = [[96, 52], [108, 62], [80, 92], [98, 98], [122, 104], [66, 138], [88, 140], [116, 146], [142, 160], [44, 178], [74, 184], [104, 182], [136, 194], [162, 204]];

export function tree(cls) {
  return `<svg class="xtree ${cls}" viewBox="0 0 200 270" aria-hidden="true">
  <ellipse class="xtree__shadow" cx="100" cy="254" rx="96" ry="11"/>
  <path fill="#6b4a32" d="M90 208h20v34H90z"/>
  ${[...TIERS].reverse().map((t, i) => `<path fill="${['#0e4a52', '#12595c', '#176a66', '#1e7d70'][i]}" d="${skirt(t)}"/><path class="xtree__snow" d="${snowEdge(t)}"/>`).join('')}
  <path class="xtree__garland" d="M72 92q30 16 58 2M58 134q42 24 86 4M40 180q60 32 122 6"/>
  ${BALLS.map(([x, y, c]) => `<circle cx="${x}" cy="${y}" r="5.4" fill="${c}"/><circle cx="${x - 1.8}" cy="${y - 1.8}" r="1.6" fill="#fff" opacity=".75"/>`).join('')}
  ${LIGHTS.map(([x, y], i) => `<circle class="xtree__light xtree__light--${i % 3}" cx="${x}" cy="${y}" r="2.3"/>`).join('')}
  <path class="xtree__star" d="M100 0l5.9 12.6 13.8 1.7-10.2 9.5 2.7 13.6-12.2-6.8-12.2 6.8 2.7-13.6-10.2-9.5 13.8-1.7z"/>
  <g>
    <path fill="#c8221b" d="M38 224h34v28H38z"/><path fill="#f3c653" d="M52 224h6v28h-6zM38 232h34v5H38z"/>
    <path fill="#2b7a8c" d="M128 230h40v22h-40z"/><path fill="#eaf7f8" d="M145 230h6v22h-6zM128 237h40v4h-40z"/>
    <path fill="#eaf7f8" d="M55 224c-10-12-18-2-6 0zm0 0c10-12 18-2 6 0zM148 230c-9-11-17-2-5 0zm0 0c9-11 17-2 5 0z"/>
  </g>
</svg>`;
}

export const drift = () => `<svg class="drift" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">
  <path class="drift__back" d="M0 62C160 20 300 66 470 50S760 8 940 40s330 34 500 0v50H0Z"/>
  <path class="drift__front" d="M0 76C190 46 330 86 540 70s290-36 500-12 290 20 400 2v30H0Z"/>
</svg>`;
