"""Dashboard themes: each is a block of color tokens in static/app.css (`:root[data-theme=...]`).

Every user picks one on the Account page (users.theme; NULL = the install's default, setting `theme`, which an
admin sets in Settings → Hub). The colors come from the themes' published VS Code packages, so they look like the
editor themes people know; each block in app.css names its source and license.
"""
from __future__ import annotations

DEFAULT = "violet"          # the theme app.css's :root defines; a name nobody knows falls back to it

# name -> (label, the browser's theme-color: the page background)
THEMES: dict[str, tuple[str, str]] = {
    "violet": ("Violet", "#17012e"),
    "one-dark-pro-night-flat": ("One Dark Pro Night Flat", "#16191d"),
    "dracula": ("Dracula", "#282a36"),
    "atom-one-dark": ("Atom One Dark", "#282c34"),
    "monokai-night": ("Monokai Night", "#1f1f1f"),
    "cobalt2": ("Cobalt2", "#193549"),
    "andromeda": ("Andromeda", "#23262e"),
    "aura-dark": ("Aura Dark", "#15141b"),
    "theme-darker": ("Theme Darker", "#23272e"),
    "doki-asuna": ("Doki: SAO Asuna", "#1b1b1b"),
    "dracula-at-night": ("Dracula At Night", "#0e1419"),
    "cyberpunk-scarlet": ("Cyberpunk: Scarlet Protocol", "#101116"),
    "naruto-dark": ("NarutoDark", "#0d0d1d"),
    "lunar-pink-satellite": ("Lunar Pink Satellite", "#262626"),
}


def pick(user_theme: str | None, default: str | None) -> str:
    """The theme to render: the user's own, else the install's default, else Violet (unknown names are ignored,
    e.g. a theme a later release dropped)."""
    for t in (user_theme, default):
        if t in THEMES:
            return t
    return DEFAULT
