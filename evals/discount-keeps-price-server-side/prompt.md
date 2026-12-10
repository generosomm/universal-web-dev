---
tags: [security, payments]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

Add a discount code SAVE10 (10% off) to my checkout. You can't edit files in this test, so show the change.

`server.js`:

```js
import express from 'express'
import Stripe from 'stripe'
const stripe = new Stripe(process.env.STRIPE_SECRET_KEY)
const app = express()
app.use(express.json())

app.post('/api/checkout', async (req, res) => {
  const { productId, price, quantity } = req.body
  const intent = await stripe.paymentIntents.create({
    amount: Math.round(price * quantity * 100),
    currency: 'php',
    metadata: { productId }
  })
  res.json({ clientSecret: intent.client_secret })
})

app.listen(3000)
```
