// Measures the first screen of a page: how much of it is picture, how many buttons are filled with
// colour, how many full-width lines divide it, how big the biggest text is next to the usual text, and how far the page slides sideways.
// Run it in the page through a browser tool's evaluate. It reads the page and changes nothing.
// Targets: references/modern-ui.md, "Measure it before you show it".
(() => {
  const W = innerWidth, H = innerHeight, step = 12, cells = new Set(), sizes = {};
  let colouredButtons = 0, lines = 0, letters = 0, biggest = 0;
  for (const e of document.querySelectorAll('body *')) {
    const r = e.getBoundingClientRect(), c = getComputedStyle(e);
    const left = Math.max(0, r.left), top = Math.max(0, r.top), right = Math.min(W, r.right), bottom = Math.min(H, r.bottom);
    if (right <= left || bottom <= top || c.visibility === 'hidden' || Number(c.opacity) === 0) continue;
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
    const [red, green, blue, alpha = 1] = (c.backgroundColor.match(/[\d.]+/g) || [0, 0, 0, 0]).map(Number);
    const button = e.matches('a, button, [role="button"], input[type="submit"]');
    if (button && r.width > 40 && alpha > 0.5 && Math.max(red, green, blue) - Math.min(red, green, blue) > 60) colouredButtons++;
    const edge = parseFloat(c.borderTopWidth) || parseFloat(c.borderBottomWidth);
    if (r.width > W * 0.4 && r.height > 20 && edge && !parseFloat(c.borderLeftWidth)) lines++;
  }
  const usual = Number(Object.entries(sizes).sort((a, b) => b[1] - a[1])[0]?.[0]) || 16;
  const all = Math.ceil(W / step) * Math.ceil(H / step);
  return { width: W, sideways: document.documentElement.scrollWidth - document.documentElement.clientWidth, // the width without the scrollbar
    pictures: `${Math.round((cells.size / all) * 100)}%`, colouredButtons, lines, scale: Number((biggest / usual).toFixed(1)), biggest, letters };
})()
