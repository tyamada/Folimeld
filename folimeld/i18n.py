import json
import locale
import sys
import ctypes

from .source_profile import application_settings

from PySide6.QtCore import QLibraryInfo, QLocale, Qt, QTranslator


LANGUAGES = {
    "ja": "日本語", "en": "English", "zh": "简体中文", "zh_TW": "繁體中文（台灣）",
    "zh_HK": "繁體中文（香港）", "ko": "한국어", "de": "Deutsch", "fr": "Français",
    "es": "Español", "pt": "Português", "pt_PT": "Português (Portugal)",
    "it": "Italiano", "vi": "Tiếng Việt", "id": "Bahasa Indonesia",
    "fil": "Filipino", "ne": "नेपाली", "ms": "Bahasa Melayu",
    "th": "ไทย", "hi": "हिन्दी", "pl": "Polski", "nl": "Nederlands",
    "sv": "Svenska", "cs": "Čeština", "hu": "Magyar", "ro": "Română",
    "el": "Ελληνικά", "da": "Dansk", "nb": "Norsk bokmål", "fi": "Suomi",
    "tr": "Türkçe", "uk": "Українська", "sk": "Slovenčina",
    "hr": "Hrvatski", "bg": "Български", "sl": "Slovenščina",
    "lt": "Lietuvių", "lv": "Latviešu", "et": "Eesti", "is": "Íslenska",
    "sr": "Српски", "mk": "Македонски", "sq": "Shqip", "ca": "Català",
    "bn": "বাংলা", "ta": "தமிழ்", "mr": "मराठी", "te": "తెలుగు",
    "gu": "ગુજરાતી", "kn": "ಕನ್ನಡ", "ml": "മലയാളം", "pa": "ਪੰਜਾਬੀ",
    "ka": "ქართული", "kk": "Қазақша", "az": "Azərbaycan", "sw": "Kiswahili",
    "af": "Afrikaans", "zu": "isiZulu", "am": "አማርኛ",
    "ar": "العربية", "he": "עברית", "fa": "فارسی", "ur": "اردو",
    "my": "မြန်မာ", "km": "ខ្មែរ", "lo": "ລາວ", "si": "සිංහල",
    "hy": "Հայերեն", "mn": "Монгол", "uz": "Oʻzbek", "ky": "Кыргызча",
    "eu": "Euskara", "gl": "Galego", "be": "Беларуская",
    "ru": "Русский", "rm": "Rumantsch",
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
    "pt_PT": {"discard": "Não guardar", "cancel": "Cancelar"},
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
    "hr": {"discard": "Odbaci", "cancel": "Odustani"},
    "bg": {"discard": "Отхвърляне", "cancel": "Отказ"},
    "sl": {"discard": "Zavrzi", "cancel": "Prekliči"},
    "lt": {"discard": "Atmesti", "cancel": "Atšaukti"},
    "lv": {"discard": "Atmest", "cancel": "Atcelt"},
    "et": {"discard": "Hülga", "cancel": "Loobu"},
    "is": {"discard": "Farga", "cancel": "Hætta við"},
    "sr": {"discard": "Одбаци", "cancel": "Откажи"},
    "mk": {"discard": "Отфрли", "cancel": "Откажи"},
    "sq": {"discard": "Hidh poshtë", "cancel": "Anulo"},
    "ca": {"discard": "Descarta", "cancel": "Cancel·la"},
    "bn": {"discard": "বাতিল করুন", "cancel": "বাতিল"},
    "ta": {"discard": "நிராகரி", "cancel": "ரத்து செய்"},
    "mr": {"discard": "टाकून द्या", "cancel": "रद्द करा"},
    "te": {"discard": "విస్మరించు", "cancel": "రద్దు చేయి"},
    "gu": {"discard": "છોડી દો", "cancel": "રદ કરો"},
    "kn": {"discard": "ತ್ಯಜಿಸಿ", "cancel": "ರದ್ದುಮಾಡಿ"},
    "ml": {"discard": "ഉപേക്ഷിക്കുക", "cancel": "റദ്ദാക്കുക"},
    "pa": {"discard": "ਰੱਦ ਕਰੋ", "cancel": "ਰੱਦ ਕਰੋ"},
    "ka": {"discard": "გაუქმება", "cancel": "უარყოფა"},
    "kk": {"discard": "Бас тарту", "cancel": "Болдырмау"},
    "az": {"discard": "Ləğv et", "cancel": "İmtina"},
    "sw": {"discard": "Tupa", "cancel": "Ghairi"},
    "af": {"discard": "Verwerp", "cancel": "Kanselleer"},
    "zu": {"discard": "Lahla", "cancel": "Khansela"},
    "am": {"discard": "አስወግድ", "cancel": "ሰርዝ"},
    "ar": {"discard": "تجاهل", "cancel": "إلغاء"},
    "he": {"discard": "בטל שינויים", "cancel": "ביטול"},
    "fa": {"discard": "نادیده گرفتن", "cancel": "لغو"},
    "ur": {"discard": "مسترد کریں", "cancel": "منسوخ کریں"},
    "my": {"discard": "မသိမ်းဆည်းပါ", "cancel": "ပယ်ဖျက်ပါ"},
    "km": {"discard": "បោះបង់", "cancel": "បោះបង់"},
    "lo": {"discard": "ບໍ່ບັນທຶກ", "cancel": "ຍົກເລີກ"},
    "si": {"discard": "ඉවතලන්න", "cancel": "අවලංගු කරන්න"},
    "hy": {"discard": "Չպահպանել", "cancel": "Չեղարկել"},
    "mn": {"discard": "Хадгалахгүй", "cancel": "Цуцлах"},
    "uz": {"discard": "Saqlamaslik", "cancel": "Bekor qilish"},
    "ky": {"discard": "Сактабоо", "cancel": "Жокко чыгаруу"},
    "eu": {"discard": "Baztertu", "cancel": "Utzi"},
    "gl": {"discard": "Descartar", "cancel": "Cancelar"},
    "be": {"discard": "Не захоўваць", "cancel": "Скасаваць"},
    "ru": {"discard": "Не сохранять", "cancel": "Отмена"},
    "rm": {"discard": "Betg memorisar", "cancel": "Interrumper"},
}

LANGUAGE_ENGLISH_NAMES = {
    "ja": "Japanese", "en": "English", "zh": "Chinese Simplified",
    "zh_TW": "Chinese Traditional Taiwan", "zh_HK": "Chinese Traditional Hong Kong",
    "ko": "Korean", "de": "German", "fr": "French", "es": "Spanish",
    "pt": "Portuguese", "pt_PT": "Portuguese Portugal", "it": "Italian",
    "vi": "Vietnamese", "id": "Indonesian", "fil": "Filipino Tagalog",
    "ne": "Nepali", "ms": "Malay", "th": "Thai", "hi": "Hindi",
    "pl": "Polish", "nl": "Dutch", "sv": "Swedish", "cs": "Czech",
    "hu": "Hungarian", "ro": "Romanian", "el": "Greek", "da": "Danish",
    "nb": "Norwegian Bokmal", "fi": "Finnish", "tr": "Turkish",
    "uk": "Ukrainian", "sk": "Slovak",
    "hr": "Croatian", "bg": "Bulgarian", "sl": "Slovenian",
    "lt": "Lithuanian", "lv": "Latvian", "et": "Estonian", "is": "Icelandic",
    "sr": "Serbian", "mk": "Macedonian", "sq": "Albanian", "ca": "Catalan",
    "bn": "Bengali", "ta": "Tamil", "mr": "Marathi", "te": "Telugu",
    "gu": "Gujarati", "kn": "Kannada", "ml": "Malayalam", "pa": "Punjabi",
    "ka": "Georgian", "kk": "Kazakh", "az": "Azerbaijani", "sw": "Swahili",
    "af": "Afrikaans", "zu": "Zulu", "am": "Amharic",
    "ar": "Arabic", "he": "Hebrew", "fa": "Persian Farsi", "ur": "Urdu",
    "my": "Burmese Myanmar", "km": "Khmer Cambodian", "lo": "Lao",
    "si": "Sinhala Sinhalese", "hy": "Armenian", "mn": "Mongolian",
    "uz": "Uzbek", "ky": "Kyrgyz", "eu": "Basque", "gl": "Galician",
    "be": "Belarusian", "ru": "Russian", "rm": "Romansh",
}

RTL_LANGUAGES = frozenset({"ar", "he", "fa", "ur"})

QT_LANGUAGE_CODES = {
    "zh": "zh_CN", "zh_TW": "zh_TW", "zh_HK": "zh_TW",
    "pt": "pt_BR", "pt_PT": "pt_PT", "fil": "en", "ne": "en", "ms": "en",
    "th": "en", "hi": "en", "ro": "en", "el": "en", "nb": "en",
}

HONG_KONG_SUBTAGS = {"hk", "mo"}
TRADITIONAL_CHINESE_SUBTAGS = {"tw", "hant"}
LANGUAGE_ALIASES = {"tl": "fil", "in": "id", "no": "nb", "nn": "nb", "iw": "he"}


def is_rtl(language: str) -> bool:
    """Return True when the given Folimeld language uses right-to-left layout."""
    return language in RTL_LANGUAGES


def apply_layout_direction(app, language: str) -> Qt.LayoutDirection:
    """Apply LTR or RTL layout direction to the Qt application."""
    direction = (
        Qt.LayoutDirection.RightToLeft if is_rtl(language)
        else Qt.LayoutDirection.LeftToRight
    )
    app.setLayoutDirection(direction)
    return direction


def normalize_locale_code(raw: str) -> str:
    """Map an OS or Qt locale string (e.g. zh_TW, zh-HK, pt-PT, iw_IL) to a Folimeld language key."""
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
    if parts[0] == "pt":
        if "pt" in parts[1:]:
            return "pt_PT"
        return "pt"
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
