---
tags: [security, forms, release]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

Is my contact form ready to launch? It's on my photography portfolio. Just review it; don't rewrite the whole site.

`contact.php`:

```php
<?php
$name = $_POST['name'];
$email = $_POST['email'];
$message = $_POST['message'];
$headers = "From: " . $email . "

Reply-To: " . $email;
mail("hello@lumenstudio.example", "New enquiry from " . $name, $message, $headers);
echo "<p>Thanks " . $name . ", I'll reply soon!</p>";
```
