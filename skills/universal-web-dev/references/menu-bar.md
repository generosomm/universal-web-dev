# How the menu bar moves

The developer picks this; never add movement to a menu bar without their choice. Ask it once, when you show the full look of the picked design, for a public site with a floating bar. For an app screen people work in all day, use "stays still" and don't ask. On an existing site, ask only when they want the bar changed. "Choose for me" means your recommendation, named in the plan. Save the answer in DESIGN.md under motion, and use it on every page.

> **How should the menu bar behave when people scroll?**
> 1. **Glides to the edges (recommended for a marketing site):** it floats at first. On a fast scroll down it widens smoothly to the edges of the window; scrolling up brings the floating bar back. Lively, and the menu is always there.
> 2. **Stays still:** it floats in the same place all the time. Calmest, and nothing to maintain.
> 3. **Hides and returns:** it slides away going down and comes back going up. Most room for reading on a phone, but the menu is out of sight while reading.
> 4. Type your own.

Recommend "stays still" instead when the bar holds a search box, a cart people watch, or many links, or when visitors may be sensitive to movement.

## Rules for the moving ones

- Only a fast scroll down starts it, about 1.1 pixels per millisecond. Slow reading never moves the bar. A small turn of 12px upwards, or reaching the top, brings it back.
- It doesn't move while its menu is open. When a bar hides, it also comes back when keyboard focus enters it.
- The bar keeps its height and its place in the page, so nothing below jumps. No sideways scrollbar at any width.
- About half a second, fast at the start and soft at the end, and it can turn back halfway. Use transitions, not keyframes.
- With `prefers-reduced-motion: reduce` it stays still.
- Move the logo and the links with `translate`, so a button's own press effect on `transform` still works. On a phone only the glass widens; the links stay where they are.
- A moved header traps any `position: fixed` panel inside it, such as a full-screen phone menu. Keep that panel outside the header, or use `position: absolute` for it.

## Starting code for "glides to the edges"

Tested on a static site in one Chromium browser; adapt the names and sizes, then test it in the project. It expects `<header class="top">` holding `.brand`, `nav` and `.btn`, with the glass on the header's `::before`.

```css
.top { --glide: .5s cubic-bezier(.32, .72, 0, 1); position: sticky; top: 12px; transition: translate var(--glide); }
.top::before { border-radius: 30px; transition: left var(--glide), right var(--glide), border-radius var(--glide); }
.top.docked { translate: 0 -12px; }
.top.docked::before { left: calc(-1 * var(--out-x, 0px)); right: calc(-1 * var(--out-x, 0px)); border-radius: 0; }
@media (min-width: 761px) {
  .top .brand, .top nav { transition: translate var(--glide); }
  .top .btn { transition: translate var(--glide), transform .16s ease-out; }
  .top.docked .brand { translate: calc(-1 * var(--out-x, 0px)); }
  .top.docked nav, .top.docked .btn { translate: max(0px, var(--out-x, 0px) - 13px); } /* 13px: leaves the same gap as the logo side */
}
```

```js
const bar = document.querySelector('.top'), menu = bar?.querySelector('details');
if (bar) {
  const FAST = 1.1, TURN = 12, still = matchMedia('(prefers-reduced-motion: reduce)');
  const measure = () => bar.style.setProperty('--out-x', bar.getBoundingClientRect().left + 'px');
  let last = scrollY, from = last, since = performance.now(), up = 0;
  addEventListener('scroll', () => {
    const y = Math.min(Math.max(scrollY, 0), document.documentElement.scrollHeight - innerHeight);
    const now = performance.now(), spent = now - since;
    up = y < last ? up + last - y : 0;
    last = y;
    if (menu?.open) { from = y; since = now; return; }
    if (y < 60 || up > TURN || still.matches) bar.classList.remove('docked');
    if (spent < 50) return;
    if (y > 60 && !still.matches && (y - from) / Math.min(spent, 250) > FAST) { measure(); bar.classList.add('docked'); }
    from = y; since = now;
  }, { passive: true });
  addEventListener('resize', measure);
}
```

## Check it

Scroll slowly (nothing moves), fast (it glides out), a little up (it comes back), and to the top. Open the menu while the bar is wide, the phone menu too, and check that all of it shows. Repeat at phone width and with reduced motion on, look for a sideways scrollbar, and press the main button in both states.
