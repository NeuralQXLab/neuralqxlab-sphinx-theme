# Adding a package to the federation navbar

The dropdown in the org bar is driven by `neuralqxlab_sphinx_theme/federation.toml`.
Open it and add an entry:

```toml
[[packages]]
name = "my-new-package"
url = "https://neuralqxlab.github.io/my-new-package/"
description = "Short description"
```

Then bump the version in `pyproject.toml`, release, and every consuming package
will show the updated dropdown on its next docs build.
