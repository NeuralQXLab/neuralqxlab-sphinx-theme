"""GitHub linkcode_resolve factory for NeuralQXLab packages.

Usage in each package's ``conf.py``::

    from neuralqxlab_sphinx_theme.linkcode import make_linkcode_resolve

    linkcode_resolve = make_linkcode_resolve(
        github_repo="my-package",
        repo_root=Path(__file__).parent.parent,
    )

The returned callable satisfies the ``sphinx.ext.linkcode`` interface and
produces URLs of the form::

    https://github.com/NeuralQXLab/<repo>/blob/main/<path/to/file.py>#L<line>
"""

from __future__ import annotations

import importlib
import inspect
import os
from pathlib import Path


def make_linkcode_resolve(github_repo: str, repo_root: str | Path):
    """Return a ``linkcode_resolve`` function for ``sphinx.ext.linkcode``.

    Args:
        github_repo: Repository name under the NeuralQXLab GitHub organisation
            (e.g. ``"netket_foundation"``).
        repo_root: Absolute path to the root of the local repository (the
            directory that contains ``pyproject.toml``). Typically
            ``Path(__file__).parent.parent`` from a ``docs/conf.py``.

    Returns:
        A ``linkcode_resolve(domain, info)`` callable ready to assign in
        ``conf.py``.
    """
    github_root = f"https://github.com/NeuralQXLab/{github_repo}/blob/main"
    repo_root = os.path.abspath(repo_root)

    def linkcode_resolve(domain: str, info: dict) -> str | None:
        if domain != "py" or not info["module"]:
            return None

        try:
            parts = (info["module"] + "." + info["fullname"]).split(".")
            obj = None
            for i in range(len(parts), 0, -1):
                try:
                    mod = importlib.import_module(".".join(parts[:i]))
                    obj = mod
                    for attr in parts[i:]:
                        obj = getattr(obj, attr)
                    break
                except (ImportError, AttributeError):
                    continue

            if obj is None:
                return None

            if isinstance(obj, property):
                obj = obj.fget

            try:
                src_file = inspect.getfile(obj)
                _, start = inspect.getsourcelines(obj)
            except (TypeError, OSError):
                return None

            rel = os.path.relpath(src_file, repo_root)
            if rel.startswith(".."):
                return None  # outside the repo (e.g. installed in site-packages)

            return f"{github_root}/{rel}#L{start}"
        except Exception:
            return None

    return linkcode_resolve
