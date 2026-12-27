CSS classes and HTML patterns used in `presentation/index.html`.

- `.matcher-tag` — Gray inline pill tag
- `.level-badge`: Green pill badge (auto-injected by JS when a `data-level` slide changes the level)

Inside `.code-block`, use these spans for syntax coloring:

```html
<div class="slide" data-slide="N">
    <h1>Title</h1>
```

Do not hardcode `<span class="level-badge">` in slide HTML. The presentation JavaScript injects and removes level badges automatically.

Journey bar color is set per level from the `LEVELS` map in the presentation JavaScript (Low, Medium, High, and Pro)
Level badges are auto-injected by JS into the `h1` of `data-level` slides when the level changes
