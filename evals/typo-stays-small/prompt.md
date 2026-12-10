---
tags: [routing, minimal]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

Here are my site's files. Fix the typo "Contcat us" in the footer, and tell me exactly what you changed. You can't edit files in this test, so show the change.

`index.html`:

```html
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Lumen Studio</title><link rel="stylesheet" href="styles.css"></head>
<body>
  <main><h1>Lumen Studio</h1><p>Portrait and event photography in Cebu.</p></main>
  <footer><a href="mailto:hello@example.com">Contcat us</a></footer>
</body>
</html>
```

`styles.css`:

```css
body{font-family:system-ui;margin:2rem}footer{margin-top:4rem}
```
