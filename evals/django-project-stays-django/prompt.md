---
tags: [stack, feature]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

This is my Django 5 project with Postgres, server-rendered templates and `django.contrib.auth`. Let a signed-in customer cancel their own order while it is still pending. You can't edit files in this test, so show the change.

`shop/models.py`:

```python
class Order(models.Model):
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default="pending")
    total = models.DecimalField(max_digits=10, decimal_places=2)
```

`shop/urls.py`:

```python
urlpatterns = [path("orders/", views.order_list, name="order_list")]
```

`shop/templates/shop/order_list.html`:

```html
{% for order in orders %}<li>#{{ order.id }} {{ order.status }}</li>{% endfor %}
```
