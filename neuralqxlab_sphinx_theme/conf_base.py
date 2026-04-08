"""Shared Sphinx configuration for NeuralQXLab packages.

Usage in each package's conf.py::

    from neuralqxlab_sphinx_theme.conf_base import *

    project = "my-package"
    release = "0.1.0"
    html_context = {**html_context, "github_repo": "my-package"}
    html_theme_options = {**html_theme_options, "logo": {"text": "my-package"}}
"""

from neuralqxlab_sphinx_theme import PACKAGES

__all__ = [
    "extensions",
    "html_theme",
    "html_theme_options",
    "html_context",
    "intersphinx_mapping",
    "myst_enable_extensions",
    "autodoc_member_order",
    "autodoc_typehints",
    "napoleon_google_docstring",
    "napoleon_numpy_docstring",
    "napoleon_use_param",
    "napoleon_use_rtype",
]

extensions = [
    "neuralqxlab_sphinx_theme",        # federation navbar + shared templates
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.intersphinx",
    "sphinx.ext.linkcode",
    "sphinx_autodoc_typehints",
    "myst_parser",
    "sphinx_design",
]

html_theme = "sphinx_book_theme"

html_theme_options = {
    # The org bar (layout.html) handles NeuralQXLab branding + federation nav.
    # This navbar belongs to the individual package.
    "navbar_start": ["navbar-logo"],
    "navbar_center": ["navbar-nav"],
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    "secondary_sidebar_items": ["page-toc"],
    "icon_links": [],          # org-level GitHub link lives in the org bar
    "logo": {
        "text": "",    # override per package: html_theme_options = {**html_theme_options, "logo": {"text": "mypackage"}}
    },
    "use_edit_page_button": True,
    "use_source_button": True,
    "show_toc_level": 2,
}

# Override github_repo in each package's conf.py
html_context = {
    "github_user": "NeuralQXLab",
    "github_repo": "",
    "github_version": "main",
    "doc_path": "docs",
    "neuralqxlab_packages": PACKAGES,
}

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "numpy": ("https://numpy.org/doc/stable", None),
    "jax": ("https://jax.readthedocs.io/en/latest", None),
    "netket": ("https://netket.readthedocs.io/en/latest", None),
}

myst_enable_extensions = [
    "colon_fence",
    "dollarmath",
    "amsmath",
]

autodoc_member_order = "bysource"
autodoc_typehints = "description"
napoleon_google_docstring = False
napoleon_numpy_docstring = True
napoleon_use_param = True
napoleon_use_rtype = True
