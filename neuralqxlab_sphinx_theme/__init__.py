"""Shared Sphinx theme/extension for NeuralQXLab packages.

Provides a common base configuration and a federation navbar that links
all NeuralQXLab packages together.
"""

import tomllib
from pathlib import Path

__version__ = "0.1.0"

_PACKAGE_DIR = Path(__file__).parent

with (_PACKAGE_DIR / "federation.toml").open("rb") as _f:
    PACKAGES = tomllib.load(_f)["packages"]


def setup(app):
    """Sphinx extension entry point."""
    from neuralqxlab_sphinx_theme.hero import setup_hero
    app.connect("builder-inited", _add_templates_and_static)
    app.add_css_file("neuralqxlab-theme.css")
    app.add_css_file("nkx-hero.css")
    setup_hero(app)
    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }


def _add_templates_and_static(app):
    """Inject our templates and static directories into the builder.

    Sphinx's BuiltinTemplateLoader resolves templates by iterating `self.loaders`
    (a list of SphinxFileSystemLoader, one per path in `loaderchain`). It also
    keeps `pathchain` in sync for mtime checks. Both must be updated because
    `builder-inited` fires after the loader is already constructed.

    Static files are copied during the finish phase, so appending to
    `html_static_path` here is safe.
    """
    from sphinx.jinja2glue import SphinxFileSystemLoader

    # --- templates ---
    templates_dir = _PACKAGE_DIR / "_templates"
    bl = getattr(app.builder, "templates", None)
    if bl is not None and hasattr(bl, "loaders"):
        if templates_dir not in bl.pathchain:
            bl.pathchain.insert(0, templates_dir)
            bl.loaders.insert(0, SphinxFileSystemLoader(templates_dir))
            bl.templatepathlen += 1

    # --- static files (CSS) ---
    static_dir = str(_PACKAGE_DIR / "_static")
    if static_dir not in app.config.html_static_path:
        app.config.html_static_path.append(static_dir)
