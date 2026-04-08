# Development

## Repo layout

Clone this repo alongside the package repos that consume it:

```
Codes/Python/
├── neuralqxlab-sphinx-theme/   ← this repo
├── netket_foundation/
└── ...
```

Then install it as an editable dependency from the consuming package:

```bash
# inside netket_foundation/
uv add --group docs --editable "../neuralqxlab-sphinx-theme"
```

Changes to templates and CSS are picked up on the next `sphinx-build` run.
Changes to `__init__.py` or `conf_base.py` don't need a reinstall either
(editable install).

## Package structure

```
neuralqxlab_sphinx_theme/
├── __init__.py          # Sphinx extension entry point
├── conf_base.py         # Shared Sphinx config — import * in conf.py
├── linkcode.py          # make_linkcode_resolve() for GitHub [source] links
├── federation.toml      # List of packages shown in the org bar dropdown
├── hero.py              # Hero section Sphinx extension helpers
├── _templates/
│   └── layout.html      # Overrides docs_navbar to inject the org bar
└── _static/
    ├── neuralqxlab-theme.css
    └── nkx-hero.css
```

## How the extension works

When Sphinx builds, `setup()` in `__init__.py` registers a `builder-inited`
hook that:

1. Inserts `_templates/` at the front of the Jinja2 template loader chain, so
   `layout.html` overrides Sphinx Book Theme's `docs_navbar` block with the
   org bar.
2. Appends `_static/` to `html_static_path` so the theme CSS is copied into
   every package's output.
3. Puts `neuralqxlab_packages` into `html_context` so the template can render
   the federation dropdown.

## Per-package overrides

| Setting | How to override |
|---------|----------------|
| Logo text | `html_theme_options = {**html_theme_options, "logo": {"text": "pkg"}}` |
| Logo image | `html_theme_options = {**html_theme_options, "logo": {"image_light": "_static/logo.webp", ...}}` |
| Docstring style | `napoleon_google_docstring = True` / `napoleon_numpy_docstring = False` (default is numpy) |
| GitHub source links | `linkcode_resolve = make_linkcode_resolve("repo-name", Path(__file__).parent.parent)` |

## `linkcode.make_linkcode_resolve`

Factory that returns a `linkcode_resolve` callable for `sphinx.ext.linkcode`
(already enabled in `conf_base`). It maps every autodoc object to its exact
line on GitHub:

```
https://github.com/NeuralQXLab/<repo>/blob/main/<path/to/file.py>#L<line>
```

Arguments:

| Argument | Type | Description |
|----------|------|-------------|
| `github_repo` | `str` | Repository name under `NeuralQXLab` |
| `repo_root` | `str \| Path` | Absolute path to the repo root — use `Path(__file__).parent.parent` from `docs/conf.py` |

Objects defined outside the repository (e.g. inherited from an installed
dependency) return `None`, so no broken links are emitted.
