# Hero section

Every package can have a hero banner on its index page. The CSS ships with the
theme and loads automatically — no extra config needed.

## Setup

**1. Create `docs/hero.html`**

```html
<style>
  /* Hide the auto-generated h1 — the wordmark replaces it */
  .bd-article h1 { display: none; }
  /* Remove the right TOC sidebar on this page only */
  .bd-main { --pst-sidebar-secondary: 0px; }
  .bd-sidebar-secondary { display: none; }
</style>

<div class="nkx-hero">
  <div class="nkx-hero-left">
    <picture>
      <source srcset="_static/logo-nameonly-transparent.webp" type="image/webp"/>
      <img class="nkx-hero-wordmark" src="_static/logo-nameonly-transparent.png" alt="My Package"/>
    </picture>
    <h2 class="nkx-hero-tagline">Short punchy tagline here.</h2>
    <p>One or two sentences describing the package.</p>
    <div class="nkx-hero-buttons">
      <a class="nkx-btn nkx-btn-primary" href="getting_started.html">Get started</a>
      <a class="nkx-btn nkx-btn-secondary" href="api/index.html">API reference</a>
    </div>
  </div>
  <div class="nkx-hero-right">
    <img src="_static/hero-image.svg" alt=""/>
  </div>
</div>
```

**2. Include it in `docs/index.md`**

````markdown
```{raw} html
:file: hero.html
```
````

Also add `"hero.html"` to `exclude_patterns` in `conf.py` so Sphinx doesn't
try to parse it as a source document.

## CSS classes

| Class | Element | Purpose |
|-------|---------|---------|
| `nkx-hero` | outer `div` | Two-column flex container with squircle background |
| `nkx-hero-left` | inner `div` | Left column (wordmark, tagline, description, buttons) |
| `nkx-hero-right` | inner `div` | Right column (illustration / logo) |
| `nkx-hero-wordmark` | `img` | Package wordmark — displayed at 260 px wide |
| `nkx-hero-tagline` | `h2` | Short bold tagline below the wordmark |
| `nkx-hero-buttons` | `div` | Flex row of CTA buttons |
| `nkx-btn nkx-btn-primary` | `a` | Filled primary button |
| `nkx-btn nkx-btn-secondary` | `a` | Outlined secondary button |

The layout stacks vertically on screens narrower than 700 px.
