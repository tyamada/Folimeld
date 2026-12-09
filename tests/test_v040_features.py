"""Tests for Folimeld 0.4.0 features: editing tools, preview, diagnostics, and 16-language i18n."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pymupdf as fitz

from folimeld.app import MainWindow
from folimeld.diagnostics import configure_logging, current_log_path, read_recent_logs
from folimeld.i18n import I18n, LANGUAGES, STANDARD_BUTTON_LABELS, normalize_locale_code
from folimeld.model import PdfDocument
from folimeld.preview_dialog import PreviewDialog
from folimeld.sample_catalogue import parse_catalogue
from folimeld.sample_catalogue_data import BUNDLED_CATALOGUE


def _make_sample_pdf(path: Path, pages: int = 3) -> Path:
    doc = fitz.open()
    for i in range(pages):
        page = doc.new_page(width=400, height=200)
        page.insert_text((20, 100), f"LEFT-{i + 1}")
        page.insert_text((240, 100), f"RIGHT-{i + 1}")
    doc.set_metadata({"title": "Sample", "author": "Tester"})
    doc.save(str(path))
    doc.close()
    return path


def test_duplicate_pages_and_undo(tmp_path: Path) -> None:
    pdf_path = _make_sample_pdf(tmp_path / "src.pdf", pages=3)
    model = PdfDocument()
    model.open(str(pdf_path))
    try:
        created = model.duplicate_pages([0, 2])
        assert created == [1, 4]
        assert model.doc is not None and model.doc.page_count == 5
        assert "LEFT-1" in model.doc[1].get_text()
        assert "LEFT-3" in model.doc[4].get_text()
        assert model.undo()
        assert model.doc.page_count == 3
    finally:
        model.close()


def test_split_pages_vertical_ltr_rtl_and_horizontal(tmp_path: Path) -> None:
    pdf_path = _make_sample_pdf(tmp_path / "spread.pdf", pages=2)
    model = PdfDocument()
    model.open(str(pdf_path))
    try:
        # Vertical LTR split of page 0 (400x200 -> two 200x200 pages)
        created = model.split_pages([0], direction="vertical", rtl=False)
        assert created == [0, 1]
        assert model.doc is not None and model.doc.page_count == 3
        assert abs(model.doc[0].rect.width - 200) < 1.0
        assert "LEFT-1" in model.doc[0].get_text()
        assert "RIGHT-1" in model.doc[1].get_text()

        # Undo and try RTL split
        assert model.undo()
        assert model.doc.page_count == 2
        created_rtl = model.split_pages([0], direction="vertical", rtl=True)
        assert created_rtl == [0, 1]
        assert "RIGHT-1" in model.doc[0].get_text()
        assert "LEFT-1" in model.doc[1].get_text()

        # Undo and try horizontal split (400x200 -> two 400x100 pages)
        assert model.undo()
        created_h = model.split_pages([0], direction="horizontal", rtl=False)
        assert created_h == [0, 1]
        assert abs(model.doc[0].rect.height - 100) < 1.0
    finally:
        model.close()


def test_trim_margins_clamped_and_undo(tmp_path: Path) -> None:
    pdf_path = _make_sample_pdf(tmp_path / "trim.pdf", pages=1)
    model = PdfDocument()
    model.open(str(pdf_path))
    try:
        assert model.doc is not None
        orig_w, orig_h = model.doc[0].cropbox.width, model.doc[0].cropbox.height
        # Clamp 90% -> 40% (leaving 20% width/height)
        model.trim_margins([0], 90.0)
        trimmed = model.doc[0].cropbox
        assert abs(trimmed.width - orig_w * 0.2) < 1.0
        assert abs(trimmed.height - orig_h * 0.2) < 1.0
        assert model.undo()
        assert abs(model.doc[0].cropbox.width - orig_w) < 1.0
    finally:
        model.close()


def test_export_selected_pages(tmp_path: Path) -> None:
    pdf_path = _make_sample_pdf(tmp_path / "all.pdf", pages=3)
    out_path = tmp_path / "subset.pdf"
    model = PdfDocument()
    model.open(str(pdf_path))
    try:
        model.export_selected([0, 2], str(out_path))
        assert out_path.exists()
        assert model.doc is not None and model.doc.page_count == 3
        with fitz.open(str(out_path)) as exported:
            assert exported.page_count == 2
            assert "LEFT-1" in exported[0].get_text()
            assert "LEFT-3" in exported[1].get_text()
            assert exported.metadata.get("title") == "Sample"
    finally:
        model.close()


def test_normalize_pdf_path() -> None:
    assert MainWindow._normalize_pdf_path("doc") == "doc.pdf"
    assert MainWindow._normalize_pdf_path("doc.pdf") == "doc.pdf"
    assert MainWindow._normalize_pdf_path("doc.pdf.pdf") == "doc.pdf"
    assert MainWindow._normalize_pdf_path("doc.PDF.pdf") == "doc.PDF"


def test_all_31_locales_complete_and_consistent() -> None:
    assert len(LANGUAGES) == 31
    assert set(LANGUAGES.keys()) == set(STANDARD_BUTTON_LABELS.keys())
    locales_dir = Path(__file__).resolve().parent.parent / "locales"
    en_data = json.loads((locales_dir / "en.json").read_text(encoding="utf-8"))
    ph_re = re.compile(r"\{[a-zA-Z0-9_]+\}")
    for lang in LANGUAGES:
        data = json.loads((locales_dir / f"{lang}.json").read_text(encoding="utf-8"))
        assert set(data.keys()) == set(en_data.keys()), f"Key mismatch in {lang}.json"
        for k, en_v in en_data.items():
            assert sorted(ph_re.findall(data[k])) == sorted(ph_re.findall(en_v)), f"Placeholder mismatch in {lang}.{k}"


def test_normalize_locale_code_new_languages() -> None:
    cases = {
        "zh_HK": "zh_HK",
        "zh-Hant-HK": "zh_HK",
        "zh_TW": "zh_TW",
        "tl_PH": "fil",
        "fil-PH": "fil",
        "in_ID": "id",
        "id_ID": "id",
        "it_IT": "it",
        "vi_VN": "vi",
        "ne_NP": "ne",
        "ms_MY": "ms",
        "th_TH": "th",
        "hi_IN": "hi",
        "pl_PL": "pl",
        "nl_NL": "nl",
        "sv_SE": "sv",
        "cs_CZ": "cs",
        "hu_HU": "hu",
        "ro_RO": "ro",
        "el_GR": "el",
        "da_DK": "da",
        "nb_NO": "nb",
        "no_NO": "nb",
        "nn_NO": "nb",
        "fi_FI": "fi",
        "tr_TR": "tr",
        "uk_UA": "uk",
        "sk_SK": "sk",
    }
    for raw, expected in cases.items():
        assert normalize_locale_code(raw) == expected, f"{raw} -> {expected}"


def test_bundled_catalogue_valid() -> None:
    entries = parse_catalogue(BUNDLED_CATALOGUE.encode("utf-8"))
    episodes = {e["episode"] for e in entries}
    assert {1, 2, 3}.issubset(episodes)
    assert len(entries) >= 51


def test_preview_dialog_zoom_and_navigation(qapp, tmp_path: Path) -> None:
    _ = qapp
    pdf_path = _make_sample_pdf(tmp_path / "prev.pdf", pages=3)
    i18n = I18n()
    i18n.load("en")
    with fitz.open(str(pdf_path)) as doc:
        dlg = PreviewDialog(doc, 0, i18n.tr, rtl=False)
        try:
            assert dlg.current_row == 0
            assert dlg.zoom_level == 1.0
            dlg.adjust_zoom(0.5)
            assert dlg.zoom_level == 1.5
            dlg.set_zoom(10.0)
            assert dlg.zoom_level == PreviewDialog.MAX_ZOOM
            dlg.step(1)
            assert dlg.current_row == 1
        finally:
            dlg.close()


def test_diagnostics_read_recent_logs(tmp_path: Path) -> None:
    configure_logging(tmp_path)
    # If already configured in another test, read_recent_logs still returns a str cleanly.
    assert isinstance(read_recent_logs(), str)
    path = current_log_path()
    assert path is None or isinstance(path, Path)
