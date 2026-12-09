"""Validate all 403 localized GitHub Pages HTML files under docs/ (13 sections x 31 languages)."""
from __future__ import annotations

import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
sys.path.insert(0, str(ROOT / "tools"))

from sync_pages_i18n import PAGE_LANGUAGES, SECTIONS, filename_for, section_url

HREFLANG_LINK_RE = re.compile(r'<link\s+rel="alternate"\s+hreflang="([^"]+)"\s+href="([^"]+)">')
CANONICAL_RE = re.compile(r'<link\s+rel="canonical"\s+href="([^"]+)">')
NAV_RE = re.compile(r"<nav\b[^>]*>(.*?)</nav>", re.DOTALL)
HREF_RE = re.compile(r'href="([^"]+)"')
CURRENT_RE = re.compile(r'<a\s+href="([^"]+)"[^>]*aria-current="page"')


def test_all_403_pages_exist_and_have_valid_hreflang_and_nav() -> None:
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

            assert f'<html lang="{lang}">' in text, f"Wrong <html lang> in {path}"

            canon = CANONICAL_RE.search(text)
            assert canon is not None and canon.group(1) == section_url(section, lang), f"Bad canonical in {path}"

            alternates = dict(HREFLANG_LINK_RE.findall(text))
            assert set(alternates.keys()) == expected_hreflangs, f"hreflang set mismatch in {path}"
            assert alternates["x-default"] == section_url(section, "en"), f"Bad x-default in {path}"

            nav_match = NAV_RE.search(text)
            assert nav_match is not None, f"Missing <nav> in {path}"
            nav_html = nav_match.group(1)
            currents = CURRENT_RE.findall(nav_html)
            assert currents == [fname], f"Expected aria-current on {fname} in {path}, got {currents}"
            for other_lang in expected_langs:
                assert f'href="{filename_for(other_lang)}"' in nav_html, f"Missing {other_lang} nav link in {path}"

            checked += 1

    assert checked == len(SECTIONS) * len(PAGE_LANGUAGES) == 403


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
