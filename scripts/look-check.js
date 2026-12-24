// Measures the first screen of a page: how much of it is picture, how many buttons are filled with
// colour, how many full-width lines divide it, how big the biggest text is next to the usual text, and how far the page slides sideways.
// Run it in the page through a browser tool's evaluate. It reads the page and changes nothing.
// Targets: references/modern-ui.md, "Measure it before you show it".
(() => {
  const W = innerWidth, H = innerHeight, step = 12, cells = new Set(), sizes = {};
  // Any colour the browser knows, as red, green, blue and alpha: painted on one pixel and read back.
  const pen = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true }), known = new Map();
  const rgba = (colour) => {
    if (!known.has(colour)) { pen.clearRect(0, 0, 1, 1); pen.fillStyle = '#0000'; pen.fillStyle = colour; pen.fillRect(0, 0, 1, 1); known.set(colour, [...pen.getImageData(0, 0, 1, 1).data]); }
    return known.get(colour);
  };
  const strong = (colour) => { const [red, green, blue, alpha] = rgba(colour); return alpha > 127 && Math.max(red, green, blue) - Math.min(red, green, blue) > 60; };
  // The part of the window an element can show in: a parent that hides or scrolls its overflow cuts it off.
  const frames = new Map();
  const frame = (e) => {
    const { position } = getComputedStyle(e), parent = position === 'fixed' ? null : position === 'absolute' && e.offsetParent !== undefined ? e.offsetParent : e.parentElement;
    if (!parent || parent === document.body || parent === document.documentElement) return [0, 0, W, H];
    if (!frames.has(parent)) {
      const [left, top, right, bottom] = frame(parent), r = parent.getBoundingClientRect(), c = getComputedStyle(parent);
      const x = c.overflowX !== 'visible', y = c.overflowY !== 'visible';
      frames.set(parent, [x ? Math.max(left, r.left) : left, y ? Math.max(top, r.top) : top, x ? Math.min(right, r.right) : right, y ? Math.min(bottom, r.bottom) : bottom]);
    }
    return frames.get(parent);
  };
  let colouredButtons = 0, lines = 0, letters = 0, biggest = 0;
  for (const e of document.querySelectorAll('body *')) {
    const r = e.getBoundingClientRect(), c = getComputedStyle(e);
    const [x0, y0, x1, y1] = frame(e), left = Math.max(x0, r.left), top = Math.max(y0, r.top), right = Math.min(x1, r.right), bottom = Math.min(y1, r.bottom);
    if (right <= left || bottom <= top || c.visibility === 'hidden' || Number(c.opacity) === 0) continue;
    if (e.checkVisibility?.({ opacityProperty: true, checkOpacity: true }) === false) continue; // inside something see-through, such as a closed menu
    const tag = e.tagName.toLowerCase();
    const picture = ['img', 'video', 'canvas'].includes(tag) || (tag === 'svg' && r.width >= 56) || /url\(/.test(c.backgroundImage);
    if (picture && r.width >= 40 && r.height >= 40) {
      for (let x = Math.ceil(left / step); x * step < right; x++) for (let y = Math.ceil(top / step); y * step < bottom; y++) cells.add(`${x},${y}`);
    }
    const text = [...e.childNodes].filter((n) => n.nodeType === 3).map((n) => n.data.trim()).join('');
    if (text && !['script', 'style'].includes(tag)) {
      const size = parseFloat(c.fontSize);
      sizes[size] = (sizes[size] || 0) + text.length;
      letters += text.length;
      biggest = Math.max(biggest, size);
    }
    const button = e.matches('a, button, [role="button"], input[type="submit"]');
    if (button && r.width > 40 && [c.backgroundColor, ...(c.backgroundImage.match(/\b(?!url)[a-z]+\([^()]*\)/g) || [])].some(strong)) colouredButtons++;
    const edge = parseFloat(c.borderTopWidth) || parseFloat(c.borderBottomWidth);
    const thin = r.height <= 2.5 && (edge || rgba(c.backgroundColor)[3] > 0); // an <hr>, or a box used as a line
    if (right - left > W * 0.4 && (thin || (r.height > 20 && edge && !parseFloat(c.borderLeftWidth)))) lines++;
  }
  const usual = Number(Object.entries(sizes).sort((a, b) => b[1] - a[1])[0]?.[0]) || 16;
  const all = Math.ceil(W / step) * Math.ceil(H / step);
  return { width: W, sideways: document.documentElement.scrollWidth - document.documentElement.clientWidth, // the width without the scrollbar
    pictures: `${Math.round((cells.size / all) * 100)}%`, colouredButtons, lines, scale: Number((biggest / usual).toFixed(1)), biggest, letters };
})()
