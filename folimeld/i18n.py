import json
import locale
import sys
import ctypes

from .source_profile import application_settings

from PySide6.QtCore import QLibraryInfo, QLocale, QTranslator


LANGUAGES = {
    "ja": "日本語", "en": "English", "zh": "简体中文", "zh_TW": "繁體中文（台灣）",
    "zh_HK": "繁體中文（香港）", "ko": "한국어", "de": "Deutsch", "fr": "Français",
    "es": "Español", "pt": "Português", "it": "Italiano", "vi": "Tiếng Việt",
    "id": "Bahasa Indonesia", "fil": "Filipino", "ne": "नेपाली", "ms": "Bahasa Melayu",
    "th": "ไทย", "hi": "हिन्दी", "pl": "Polski", "nl": "Nederlands",
    "sv": "Svenska", "cs": "Čeština", "hu": "Magyar", "ro": "Română",
    "el": "Ελληνικά", "da": "Dansk", "nb": "Norsk bokmål", "fi": "Suomi",
    "tr": "Türkçe", "uk": "Українська", "sk": "Slovenčina",
}

STANDARD_BUTTON_LABELS = {
    "ja": {"discard": "保存しない", "cancel": "キャンセル"},
    "en": {"discard": "Discard", "cancel": "Cancel"},
    "zh": {"discard": "不保存", "cancel": "取消"},
    "zh_TW": {"discard": "不儲存", "cancel": "取消"},
    "zh_HK": {"discard": "不儲存", "cancel": "取消"},
    "ko": {"discard": "저장 안 함", "cancel": "취소"},
    "de": {"discard": "Nicht speichern", "cancel": "Abbrechen"},
    "fr": {"discard": "Ne pas enregistrer", "cancel": "Annuler"},
    "es": {"discard": "No guardar", "cancel": "Cancelar"},
    "pt": {"discard": "Não guardar", "cancel": "Cancelar"},
    "it": {"discard": "Non salvare", "cancel": "Annulla"},
    "vi": {"discard": "Không lưu", "cancel": "Hủy"},
    "id": {"discard": "Jangan simpan", "cancel": "Batal"},
    "fil": {"discard": "Huwag i-save", "cancel": "Kanselahin"},
    "ne": {"discard": "बचत नगर्नुहोस्", "cancel": "रद्द गर्नुहोस्"},
    "ms": {"discard": "Jangan simpan", "cancel": "Batal"},
    "th": {"discard": "ไม่บันทึก", "cancel": "ยกเลิก"},
    "hi": {"discard": "सहेजें नहीं", "cancel": "रद्द करें"},
    "pl": {"discard": "Nie zapisuj", "cancel": "Anuluj"},
    "nl": {"discard": "Niet opslaan", "cancel": "Annuleren"},
    "sv": {"discard": "Spara inte", "cancel": "Avbryt"},
    "cs": {"discard": "Neukládat", "cancel": "Zrušit"},
    "hu": {"discard": "Elvetés", "cancel": "Mégse"},
    "ro": {"discard": "Nu salva", "cancel": "Anulează"},
    "el": {"discard": "Απόρριψη", "cancel": "Ακύρωση"},
    "da": {"discard": "Gem ikke", "cancel": "Annuller"},
    "nb": {"discard": "Ikke lagre", "cancel": "Avbryt"},
    "fi": {"discard": "Älä tallenna", "cancel": "Peruuta"},
    "tr": {"discard": "Kaydetme", "cancel": "İptal"},
    "uk": {"discard": "Не зберігати", "cancel": "Скасувати"},
    "sk": {"discard": "Neukladať", "cancel": "Zrušiť"},
}

QT_LANGUAGE_CODES = {
    "zh": "zh_CN", "zh_TW": "zh_TW", "zh_HK": "zh_TW",
    "pt": "pt_BR", "fil": "en", "ne": "en", "ms": "en",
    "th": "en", "hi": "en", "ro": "en", "el": "en", "nb": "en",
}

HONG_KONG_SUBTAGS = {"hk", "mo"}
TRADITIONAL_CHINESE_SUBTAGS = {"tw", "hant"}
LANGUAGE_ALIASES = {"tl": "fil", "in": "id", "no": "nb", "nn": "nb"}


def normalize_locale_code(raw: str) -> str:
    """Map an OS or Qt locale string (e.g. zh_TW, zh-HK, ko_KR, tl_PH) to a Folimeld language key."""
    if not raw:
        return "en"
    parts = [p.lower() for p in raw.replace("-", "_").split("_") if p]
    if not parts or parts[0] in {"c", "posix"}:
        return "en"
    if parts[0] == "zh":
        if any(sub in HONG_KONG_SUBTAGS for sub in parts[1:]):
            return "zh_HK"
        if any(sub in TRADITIONAL_CHINESE_SUBTAGS for sub in parts[1:]):
            return "zh_TW"
        return "zh"
    return LANGUAGE_ALIASES.get(parts[0], parts[0])


def install_qt_translator(app, language: str) -> QTranslator:
    """Translate standard Qt widgets into the application's selected language."""
    translator = QTranslator(app)
    code = QT_LANGUAGE_CODES.get(language, language)
    translations = QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)
    if translator.load(f"qtbase_{code}", translations):
        app.installTranslator(translator)
    return translator


class I18n:
    def __init__(self) -> None:
        settings = application_settings()
        saved = settings.value("language", "system")
        system = self._system_language()
        self.language = system if saved == "system" and system in LANGUAGES else saved
        if self.language not in LANGUAGES:
            self.language = "en"
        self._data: dict[str, str] = {}
        self.load(self.language)

    @staticmethod
    def _system_language() -> str:
        """Return the active UI language, falling back to English on generic locales."""
        if sys.platform == "win32":
            try:
                language_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()
                windows_name = locale.windows_locale.get(language_id, "")
                if windows_name:
                    return normalize_locale_code(windows_name)
            except (AttributeError, OSError):
                pass

        return normalize_locale_code(QLocale.system().name())

    def load(self, language: str) -> None:
        from .resources import resource_root
        root = resource_root()
        path = root / "locales" / f"{language}.json"
        fallback = root / "locales" / "en.json"
        with fallback.open(encoding="utf-8") as handle:
            self._data = json.load(handle)
        if path != fallback and path.exists():
            with path.open(encoding="utf-8") as handle:
                self._data.update(json.load(handle))
        self._data.update(STANDARD_BUTTON_LABELS[language])
        self.language = language

    def tr(self, key: str, **values: object) -> str:
        return self._data.get(key, key).format(**values)
