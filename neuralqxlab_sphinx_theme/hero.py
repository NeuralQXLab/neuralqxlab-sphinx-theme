"""``nkx-hero`` directive for NeuralQXLab package landing pages.

Usage in ``docs/index.md``::

    :::{nkx-hero}
    :wordmark: _static/logo-nameonly-transparent.webp
    :wordmark-fallback: _static/logo-nameonly-transparent.png
    :wordmark-alt: My Package
    :tagline: Short punchy tagline here.
    :image: _static/hero.svg
    :image-alt: Illustration
    :primary-button: Get started | getting_started.html
    :secondary-button: API reference | api/index.html

    One or two sentences describing the package. Inline *markup* works.
    :::

Options
-------
wordmark
    Path to the WebP wordmark image (relative to the built ``_static/``
    directory, e.g. ``_static/logo.webp``).
wordmark-fallback
    PNG fallback for browsers without WebP support. Defaults to the
    wordmark path with ``.webp`` replaced by ``.png``; only set this
    if the PNG lives at a different path.
wordmark-alt
    Alt text for the wordmark image.
tagline
    Short bold tagline rendered as an ``<h2>`` below the wordmark.
image
    Path to the right-hand illustration/image.
image-alt
    Alt text for the illustration.
primary-button
    Label and URL separated by ``|``, e.g. ``Get started | getting_started.html``.
secondary-button
    Same format as *primary-button*.

Body
----
The directive body is rendered as the description paragraph. Inline RST/MyST
markup (bold, italic, code, cross-references) is fully supported.

Page-level side effects
-----------------------
The directive automatically injects a ``<style>`` block that:

* hides the auto-generated ``h1`` (the wordmark replaces it as the visual title)
* removes the secondary (right) sidebar so the hero fills the full content width

"""

from __future__ import annotations

import html as html_module
import re  # for wordmark-fallback auto-derivation

from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util.docutils import SphinxDirective


def _parse_button(value: str) -> tuple[str, str]:
    """Split ``"Label | href"`` into ``(label, href)``."""
    parts = value.split("|", 1)
    return parts[0].strip(), parts[1].strip() if len(parts) > 1 else "#"


class NkxHeroDirective(SphinxDirective):
    """Render a hero banner on a package landing page."""

    has_content = True
    option_spec = {
        "wordmark": directives.unchanged,
        "wordmark-fallback": directives.unchanged,
        "wordmark-alt": directives.unchanged,
        "tagline": directives.unchanged,
        "image": directives.unchanged,
        "image-alt": directives.unchanged,
        "primary-button": directives.unchanged,
        "secondary-button": directives.unchanged,
    }

    def run(self) -> list[nodes.Node]:
        opt = self.options

        # ── page-level overrides (scoped to this page via inline <style>) ──
        page_style = nodes.raw(
            "",
            (
                "<style>\n"
                "  /* nkx-hero: hide auto-generated h1 and right sidebar */\n"
                "  .bd-article h1 { display: none; }\n"
                "  .bd-main { --pst-sidebar-secondary: 0px; }\n"
                "  .bd-sidebar-secondary { display: none; }\n"
                "</style>\n"
            ),
            format="html",
        )

        # ── wordmark ────────────────────────────────────────────────────────
        if "wordmark" in opt:
            alt = html_module.escape(opt.get("wordmark-alt", ""))
            webp = html_module.escape(opt["wordmark"])
            auto_fallback = re.sub(r"\.webp$", ".png", opt["wordmark"], flags=re.IGNORECASE)
            fallback = html_module.escape(opt.get("wordmark-fallback", auto_fallback))
            wordmark_html = (
                f'<picture>\n'
                f'  <source srcset="{webp}" type="image/webp"/>\n'
                f'  <img class="nkx-hero-wordmark" src="{fallback}" alt="{alt}"/>\n'
                f'</picture>\n'
            )
        else:
            wordmark_html = ""

        # ── tagline ─────────────────────────────────────────────────────────
        tagline_html = ""
        if "tagline" in opt:
            tagline_html = f'<h2 class="nkx-hero-tagline">{html_module.escape(opt["tagline"])}</h2>\n'

        # ── buttons ─────────────────────────────────────────────────────────
        buttons_html = ""
        for key, css_cls in (
            ("primary-button", "nkx-btn-primary"),
            ("secondary-button", "nkx-btn-secondary"),
        ):
            if key in opt:
                label, href = _parse_button(opt[key])
                buttons_html += (
                    f'<a class="nkx-btn {css_cls}" href="{html_module.escape(href)}">'
                    f'{html_module.escape(label)}</a>\n'
                )

        # ── hero open + left column ──────────────────────────────────────────
        hero_open = nodes.raw(
            "",
            (
                '<div class="nkx-hero">\n'
                '  <div class="nkx-hero-left">\n'
                + wordmark_html
                + tagline_html
            ),
            format="html",
        )

        # ── description body (parsed as normal RST/MyST) ────────────────────
        description = nodes.container(classes=["nkx-hero-description"])
        self.state.nested_parse(self.content, self.content_offset, description)

        # ── close left column + buttons + right image ────────────────────────
        right_html = ""
        if "image" in opt:
            img_alt = html_module.escape(opt.get("image-alt", ""))
            img_src = html_module.escape(opt["image"])
            right_html = (
                f'  <div class="nkx-hero-right">\n'
                f'    <img src="{img_src}" alt="{img_alt}"/>\n'
                f'  </div>\n'
            )

        hero_close = nodes.raw(
            "",
            (
                f'    <div class="nkx-hero-buttons">\n'
                f'      {buttons_html}'
                f'    </div>\n'
                f'  </div>\n'
                + right_html
                + '</div>\n'
            ),
            format="html",
        )

        return [page_style, hero_open, description, hero_close]


def setup_hero(app):
    app.add_directive("nkx-hero", NkxHeroDirective)
