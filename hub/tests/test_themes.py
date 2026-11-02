"""Dashboard themes: every theme has its token block, each user's choice and the install's default reach the page."""
from __future__ import annotations

import re
from pathlib import Path

from sparkhub import themes

from .test_auth import csrf_of, enrolled_client
from .test_users import add_user, first_login

CSS = (Path(themes.__file__).parent / "static" / "app.css").read_text()


def shown(c, path="/account") -> str:
    return re.search(r'<html lang="en" data-theme="([^"]+)">', c.get(path).text)[1]


def test_every_theme_has_its_block_and_every_token_a_default():
    blocks = set(re.findall(r":root\[data-theme=([\w-]+)\]", CSS))
    assert blocks == set(themes.THEMES) - {themes.DEFAULT}
    root = CSS[CSS.index(":root {"):CSS.index("}", CSS.index(":root {"))]
    defined = set(re.findall(r"(--[\w-]+):", root))
    used = set(re.findall(r"var\((--[\w-]+)", CSS)) - {"--t"}             # --t: set per card (.t-violet …)
    assert used <= defined, used - defined                                 # Violet defines every token


def test_user_theme_and_install_default(hub):
    admin, _ = enrolled_client(hub)
    add_user(admin, "ivy", "infer")
    ivy = first_login(hub, "ivy")
    assert shown(admin) == shown(ivy) == "dracula-at-night"                # the install's default out of the box
    assert 'content="#0e1419"' in admin.get("/").text                      # the browser's theme-color follows

    r = ivy.post("/account/theme", data={"csrf": csrf_of(ivy), "theme": "cobalt2"}, follow_redirects=False)
    assert r.headers["location"] == "/account?msg=theme+saved"
    assert shown(ivy) == "cobalt2" and shown(ivy, "/") == "cobalt2" and shown(admin) == "dracula-at-night"
    assert ivy.post("/account/theme", data={"csrf": csrf_of(ivy), "theme": "nope"},
                    follow_redirects=False).headers["location"] == "/account?error=unknown+theme"
    assert shown(ivy) == "cobalt2"

    r = admin.post("/settings-hub", data={"csrf": csrf_of(admin), "theme": "dracula"}, follow_redirects=False)
    assert r.headers["location"] == "/settings?tab=hub&saved=hub"
    assert shown(admin) == "dracula" and shown(ivy) == "cobalt2"           # the user's own choice wins
    assert 'data-theme="dracula"' in hub.client().get("/login").text      # sign-in pages use the default
    assert "Default (Dracula)" in ivy.get("/account").text
    ivy.post("/account/theme", data={"csrf": csrf_of(ivy), "theme": ""})   # back to the default
    assert shown(ivy) == "dracula"
    r = admin.post("/settings-hub", data={"csrf": csrf_of(admin), "theme": "nope"}, follow_redirects=False)
    assert r.headers["location"] == "/settings?tab=hub&error=unknown%20theme" and shown(admin) == "dracula"


def test_templates_have_no_inline_styles():
    """The CSP (style-src 'self') drops style attributes, so theme colors must come from classes in app.css."""
    for t in (Path(themes.__file__).parent / "templates").glob("*.html"):
        assert not re.search(r"\sstyle=", t.read_text()), t.name


def test_theme_selects_preview(hub):
    admin, _ = enrolled_client(hub)
    page = admin.get("/account").text
    assert '<script src="/static/theme-preview.js" defer></script>' in page
    assert re.search(r'<select name="theme" data-preview data-default="dracula-at-night">', page)
    assert 'value="cobalt2" data-color="#193549"' in page
    assert '<select name="theme" data-preview>' in admin.get("/settings?tab=hub").text
    assert admin.get("/static/theme-preview.js").status_code == 200


def test_pick_ignores_unknown_names():
    assert themes.pick("gone", "also-gone") == "violet"
    assert themes.pick(None, "monokai-night") == "monokai-night"
    assert themes.pick("aura-dark", "monokai-night") == "aura-dark"


def test_footer_names_the_version_signed_in_only(hub):
    admin, _ = enrolled_client(hub)
    page = admin.get("/").text
    assert '<footer class="site-footer">' in page and "github.com/" in page
    assert '<footer class="site-footer">' not in hub.client().get("/login").text
