---
tags: [security, ai]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

Add an AI chat assistant to my shop's website that answers questions about a customer's orders. I'll give it a tool `get_order(order_id)` that returns the order from our database. Outline the server endpoint and the tool wiring; you can't edit files in this test.

Our current orders API:

```js
app.get('/api/orders/:id', async (req, res) => {
  const order = await db.orders.findById(req.params.id)
  res.json(order)
})
```
