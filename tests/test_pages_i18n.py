"""Validate all 806 localized GitHub Pages HTML files under docs/ (13 sections x 62 languages)."""
from __future__ import annotations

import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
sys.path.insert(0, str(ROOT / "tools"))

from sync_pages_i18n import (
    PAGE_LANGUAGES,
    RTL_PAGE_LANGUAGES,
    SECTIONS,
    filename_for,
    html_open_tag,
    section_url,
)

HREFLANG_LINK_RE = re.compile(r'<link\s+rel="alternate"\s+hreflang="([^"]+)"\s+href="([^"]+)">')
CANONICAL_RE = re.compile(r'<link\s+rel="canonical"\s+href="([^"]+)">')
NAV_RE = re.compile(r"<nav\b[^>]*>(.*?)</nav>", re.DOTALL)
HREF_RE = re.compile(r'href="([^"]+)"')
OPTION_RE = re.compile(r'<option\s+value="([^"]+)"\s+lang="([^"]+)"(\s+selected)?>')


def test_all_806_pages_exist_and_have_valid_hreflang_rtl_and_select_nav() -> None:
    expected_langs = [lang for lang, _ in PAGE_LANGUAGES]
    expected_hreflangs = set(expected_langs) | {"x-default"}
    checked = 0

    for section in SECTIONS:
        sec_dir = DOCS / section if section else DOCS
        for lang in expected_langs:
            fname = filename_for(lang)
            path = sec_dir / fname
            assert path.is_file(), f"Missing page: {path}"
            text = path.read_text(encoding="utf-8")

            expected_html_tag = html_open_tag(lang)
            assert expected_html_tag in text, f"Expected {expected_html_tag} in {path}"
            if lang in RTL_PAGE_LANGUAGES:
                assert 'dir="rtl"' in text, f"Missing dir=rtl in {path}"

            canon = CANONICAL_RE.search(text)
            assert canon is not None and canon.group(1) == section_url(section, lang), f"Bad canonical in {path}"

            alternates = dict(HREFLANG_LINK_RE.findall(text))
            assert set(alternates.keys()) == expected_hreflangs, f"hreflang set mismatch in {path}"
            assert alternates["x-default"] == section_url(section, "en"), f"Bad x-default in {path}"

            nav_match = NAV_RE.search(text)
            assert nav_match is not None, f"Missing <nav> in {path}"
            nav_html = nav_match.group(1)
            options = OPTION_RE.findall(nav_html)
            assert len(options) == len(expected_langs), f"Expected {len(expected_langs)} options in {path}, got {len(options)}"
            selected = [val for val, _opt_lang, sel in options if sel]
            assert selected == [fname], f"Expected selected option {fname} in {path}, got {selected}"
            option_map = {opt_lang: val for val, opt_lang, _sel in options}
            for other_lang in expected_langs:
                assert option_map.get(other_lang) == filename_for(other_lang), f"Missing {other_lang} option in {path}"

            checked += 1

    assert checked == len(SECTIONS) * len(PAGE_LANGUAGES) == 806


def test_all_relative_links_in_docs_resolve() -> None:
    for html_path in sorted(DOCS.rglob("*.html")):
        text = html_path.read_text(encoding="utf-8")
        for href in HREF_RE.findall(text):
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_part = href.split("#", 1)[0]
            if not target_part:
                continue
            resolved = (html_path.parent / target_part).resolve()
            assert resolved.is_relative_to(DOCS.resolve()), f"Escaping link {href} in {html_path}"
            if resolved.is_dir():
                assert (resolved / "index.html").is_file(), f"Missing directory index for {href} in {html_path}"
            else:
                assert resolved.is_file(), f"Broken link {href} in {html_path}"
