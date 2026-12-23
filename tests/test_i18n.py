import json
import re
import unittest
from unittest import mock
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

from folimeld.i18n import (
    I18n,
    LANGUAGES,
    LANGUAGE_ENGLISH_NAMES,
    QT_LANGUAGE_CODES,
    RTL_LANGUAGES,
    STANDARD_BUTTON_LABELS,
    apply_layout_direction,
    install_qt_translator,
    is_rtl,
    normalize_locale_code,
)
from folimeld.language_dialog import LanguageDialog


class SystemLanguageTests(unittest.TestCase):
    def test_system_language_is_a_supported_locale_code(self):
        self.assertIn(I18n._system_language(), LANGUAGES)

    def test_generic_locale_falls_back_to_english(self):
        with (mock.patch("folimeld.i18n.sys.platform", "linux"),
              mock.patch("folimeld.i18n.QLocale.system") as system):
            system.return_value.name.return_value = "C"
            self.assertEqual(I18n._system_language(), "en")

    def test_normalize_locale_code_routes_traditional_and_simplified_chinese(self):
        cases = [
            ("zh_TW", "zh_TW"),
            ("zh-TW", "zh_TW"),
            ("zh_HK", "zh_HK"),
            ("zh-HK", "zh_HK"),
            ("zh_MO", "zh_HK"),
            ("zh-Hant", "zh_TW"),
            ("zh-Hant-TW", "zh_TW"),
            ("zh_CN", "zh"),
            ("zh-CN", "zh"),
            ("zh_SG", "zh"),
            ("zh-Hans", "zh"),
            ("ko_KR", "ko"),
            ("ko-KR", "ko"),
            ("ja_JP", "ja"),
            ("en_US", "en"),
            ("pt_PT", "pt_PT"),
            ("pt-PT", "pt_PT"),
            ("pt_BR", "pt"),
            ("pt", "pt"),
            ("iw_IL", "he"),
            ("he-IL", "he"),
            ("ar_SA", "ar"),
            ("fa_IR", "fa"),
            ("ur_PK", "ur"),
            ("C", "en"),
            ("", "en"),
        ]
        for raw, expected in cases:
            with self.subTest(raw=raw):
                self.assertEqual(normalize_locale_code(raw), expected)

    def test_all_languages_define_edit_labels(self):
        locales = Path(__file__).resolve().parent.parent / "locales"
        for path in locales.glob("*.json"):
            with self.subTest(language=path.stem):
                data = json.loads(path.read_text(encoding="utf-8"))
                self.assertTrue(data["insert_blank"])
                self.assertTrue(data["delete"])
                self.assertTrue(data["cannot_delete_all"])

    def test_all_locales_are_complete(self):
        locales = Path(__file__).resolve().parent.parent / "locales"
        en = json.loads((locales / "en.json").read_text(encoding="utf-8"))
        ja = json.loads((locales / "ja.json").read_text(encoding="utf-8"))
        required = set(en) | set(ja)
        for code in LANGUAGES:
            with self.subTest(language=code):
                data = json.loads((locales / f"{code}.json").read_text(encoding="utf-8"))
                missing = sorted(required - set(data))
                self.assertEqual(missing, [])
                self.assertTrue(all(isinstance(v, str) and v.strip() for v in data.values()))

    def test_all_languages_define_standard_button_labels(self):
        self.assertEqual(set(STANDARD_BUTTON_LABELS), set(LANGUAGES))
        for language, labels in STANDARD_BUTTON_LABELS.items():
            with self.subTest(language=language):
                self.assertTrue(labels["discard"])
                self.assertTrue(labels["cancel"])

    def test_no_unexpected_english_residue_in_non_english_locales(self):
        locales = Path(__file__).resolve().parent.parent / "locales"
        en = json.loads((locales / "en.json").read_text(encoding="utf-8"))
        # Keys that are legitimately identical to English across languages (proper nouns / format-only)
        universal_allow = {"app_name", "support_owned_tier"}
        # Genuine cognates / standard localized terms identical to English
        cognate_allow = {
            "de": {"button_display_text", "details", "supporter_tier_bronze", "supporter_tier_gold"},
            "fr": {"page", "pages_count", "version_text", "image_count", "supporter_tier_bronze", "preview_page_status"},
            "es": {"error", "no"},
            "pt": {"supporter_tier_bronze"},
            "it": {"file", "no"},
            "id": {"sample_episode", "file", "edit"},
            "fil": {"button_display_icon", "file", "error", "subtitle", "source_code", "supporter_tier_bronze", "supporter_tier_silver", "supporter_tier_gold"},
            "nl": {"help", "details", "supporter", "supporter_badge", "store_update_available"},
            "sv": {"button_display_text", "version_text", "supporter", "supporter_badge", "supporter_tier_silver", "supporter_badge_silver", "supporter_silver"},
            "cs": {"button_display_text"},
            "ro": {"button_display_text"},
            "da": {"sample_episode", "version_text", "supporter_tier_bronze"},
            "nb": {"sample_episode"},
            "sk": {"button_display_text"},
            "ca": {"button_display_text", "error", "no", "supporter_tier_bronze"},
            "pt_PT": {"supporter_tier_bronze"},
            "af": {"sample_episode"},
            "rm": {"button_display_text"},
        }
        for code in LANGUAGES:
            if code == "en":
                continue
            with self.subTest(language=code):
                data = json.loads((locales / f"{code}.json").read_text(encoding="utf-8"))
                allowed = universal_allow | cognate_allow.get(code, set())
                identical = sorted(
                    k for k, v in data.items()
                    if v == en[k] and k not in allowed
                )
                self.assertEqual(identical, [], f"Unexpected English residue in {code}.json: {identical}")

    def test_all_languages_load_cleanly_via_i18n(self):
        i18n = I18n()
        for code in LANGUAGES:
            with self.subTest(language=code):
                i18n.load(code)
                self.assertEqual(i18n.language, code)
                self.assertTrue(i18n.tr("app_name"))
                self.assertTrue(i18n.tr("discard"))
                self.assertTrue(i18n.tr("cancel"))

    def test_qt_translator_uses_qt_locale_aliases(self):
        app = mock.Mock()
        translator = mock.Mock()
        with (mock.patch("folimeld.i18n.QTranslator", return_value=translator),
              mock.patch("folimeld.i18n.QLibraryInfo.path", return_value="translations")):
            translator.load.return_value = True
            result = install_qt_translator(app, "zh")

        self.assertIs(result, translator)
        translator.load.assert_called_once_with(
            f"qtbase_{QT_LANGUAGE_CODES['zh']}", "translations",
        )
        app.installTranslator.assert_called_once_with(translator)

    def test_all_locales_preserve_placeholders(self):
        locales = Path(__file__).resolve().parent.parent / "locales"
        en = json.loads((locales / "en.json").read_text(encoding="utf-8"))
        placeholder_re = re.compile(r"\{[a-zA-Z0-9_]+\}")
        expected = {k: set(placeholder_re.findall(v)) for k, v in en.items()}
        for code in LANGUAGES:
            with self.subTest(language=code):
                data = json.loads((locales / f"{code}.json").read_text(encoding="utf-8"))
                for key, exp_phs in expected.items():
                    actual = set(placeholder_re.findall(data[key]))
                    self.assertEqual(actual, exp_phs, f"Placeholder mismatch in {code}.json[{key}]")

    def test_all_languages_have_english_search_names(self):
        self.assertTrue(set(LANGUAGES).issubset(set(LANGUAGE_ENGLISH_NAMES)))

    def test_rtl_detection_and_layout_direction(self):
        app = mock.Mock()
        for rtl_code in ("ar", "he", "fa", "ur"):
            self.assertTrue(is_rtl(rtl_code))
            direction = apply_layout_direction(app, rtl_code)
            self.assertEqual(direction, Qt.LayoutDirection.RightToLeft)
        for ltr_code in ("en", "ja", "pt_PT", "hi", "bn"):
            self.assertFalse(is_rtl(ltr_code))
            direction = apply_layout_direction(app, ltr_code)
            self.assertEqual(direction, Qt.LayoutDirection.LeftToRight)
        self.assertEqual(RTL_LANGUAGES, frozenset({"ar", "he", "fa", "ur"}))

    def test_language_dialog_search_and_selection(self):
        _app = QApplication.instance() or QApplication([])
        i18n = I18n()
        i18n.load("en")
        dialog = LanguageDialog(i18n.tr, "ja")
        self.assertEqual(dialog.list_widget.count(), len(LANGUAGES))
        self.assertEqual(dialog.list_widget.currentItem().data(Qt.ItemDataRole.UserRole), "ja")

        # Filter by English name
        dialog.search_edit.setText("German")
        visible = [
            dialog.list_widget.item(i).data(Qt.ItemDataRole.UserRole)
            for i in range(dialog.list_widget.count())
            if not dialog.list_widget.item(i).isHidden()
        ]
        self.assertEqual(visible, ["de"])

        # Filter by BCP 47 code with hyphen
        dialog.search_edit.setText("pt-pt")
        visible_pt = [
            dialog.list_widget.item(i).data(Qt.ItemDataRole.UserRole)
            for i in range(dialog.list_widget.count())
            if not dialog.list_widget.item(i).isHidden()
        ]
        self.assertEqual(visible_pt, ["pt_PT"])

        # Filter by Arabic native name
        dialog.search_edit.setText("العربية")
        visible_ar = [
            dialog.list_widget.item(i).data(Qt.ItemDataRole.UserRole)
            for i in range(dialog.list_widget.count())
            if not dialog.list_widget.item(i).isHidden()
        ]
        self.assertEqual(visible_ar, ["ar"])

        dialog._accept_current()
        self.assertEqual(dialog.selected_language, "ar")
        dialog.close()

    def test_supported_language_count_is_75(self):
        self.assertEqual(len(LANGUAGES), 75)


if __name__ == "__main__":
    unittest.main()
