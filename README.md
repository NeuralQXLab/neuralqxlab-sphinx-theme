# neuralqxlab-sphinx-theme

Shared Sphinx theme for all NeuralQXLab packages. It wraps
[Sphinx Book Theme](https://sphinx-book-theme.readthedocs.io) and adds a
federation org bar (the dark strip at the top of every page) that links all
packages together, plus sensible shared defaults so every package's `conf.py`
stays short.

## Quick setup

Add it to your package's docs dependencies:

```toml
# pyproject.toml
[dependency-groups]
docs = [
    "neuralqxlab-sphinx-theme",
    "sphinx-autobuild>=2024.0",
]

[tool.uv.sources]
neuralqxlab-sphinx-theme = { path = "../neuralqxlab-sphinx-theme", editable = true }
```

Then in `docs/conf.py`:

```python
from pathlib import Path
from neuralqxlab_sphinx_theme.conf_base import *
from neuralqxlab_sphinx_theme.linkcode import make_linkcode_resolve

project = "my-package"
copyright = "2024, NeuralQXLab"
author = "NeuralQXLab"
release = "0.1.0"

html_title = "my-package"
html_context = {**html_context, "github_repo": "my-package"}
html_theme_options = {**html_theme_options, "logo": {"text": "my-package"}}
html_static_path = ["_static"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "README.md"]

linkcode_resolve = make_linkcode_resolve(
    github_repo="my-package",
    repo_root=Path(__file__).parent.parent,
)
```

That's it — the org bar, shared CSS, and GitHub source links are all wired up.

## More

- [Adding a package to the federation navbar](docs/federation.md)
- [Hero section](docs/hero.md)
- [Development](docs/development.md)
