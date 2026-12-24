"""Synchronize GitHub Pages (docs/) across all 75 supported Folimeld UI languages.

- Updates <link rel="alternate" hreflang=...> and <nav> <select> language switchers
  in all existing 16-language HTML pages across all 13 sections.
- Generates localized HTML pages for the 59 additional languages (including RTL
  dir="rtl" support for ar, he, fa, ur) across all 13 sections (975 pages total).
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BASE_URL = "https://tyamada.github.io/Folimeld"

# (bcp47 / filename suffix, display label, sample_catalogue_lang)
PAGE_LANGUAGES: list[tuple[str, str]] = [
    ("en", "English"),
    ("ja", "日本語"),
    ("de", "Deutsch"),
    ("zh-TW", "繁體中文（台灣）"),
    ("zh-HK", "繁體中文（香港）"),
    ("ne", "नेपाली"),
    ("es", "Español"),
    ("fr", "Français"),
    ("ko", "한국어"),
    ("pt", "Português"),
    ("zh-Hans", "简体中文"),
    ("it", "Italiano"),
    ("vi", "Tiếng Việt"),
    ("id", "Bahasa Indonesia"),
    ("fil", "Filipino"),
    ("ms", "Bahasa Melayu"),
    ("th", "ไทย"),
    ("hi", "हिन्दी"),
    ("pl", "Polski"),
    ("nl", "Nederlands"),
    ("sv", "Svenska"),
    ("cs", "Čeština"),
    ("hu", "Magyar"),
    ("ro", "Română"),
    ("el", "Ελληνικά"),
    ("da", "Dansk"),
    ("nb", "Norsk bokmål"),
    ("fi", "Suomi"),
    ("tr", "Türkçe"),
    ("uk", "Українська"),
    ("sk", "Slovenčina"),
    ("pt-PT", "Português (Portugal)"),
    ("hr", "Hrvatski"),
    ("bg", "Български"),
    ("sl", "Slovenščina"),
    ("lt", "Lietuvių"),
    ("lv", "Latviešu"),
    ("et", "Eesti"),
    ("is", "Íslenska"),
    ("sr", "Српски"),
    ("mk", "Македонски"),
    ("sq", "Shqip"),
    ("ca", "Català"),
    ("bn", "বাংলা"),
    ("ta", "தமிழ்"),
    ("mr", "मराठी"),
    ("te", "తెలుగు"),
    ("gu", "ગુજરાતી"),
    ("kn", "ಕನ್ನಡ"),
    ("ml", "മലയാളം"),
    ("pa", "ਪੰਜਾਬੀ"),
    ("ka", "ქართული"),
    ("kk", "Қазақша"),
    ("az", "Azərbaycan"),
    ("sw", "Kiswahili"),
    ("af", "Afrikaans"),
    ("zu", "isiZulu"),
    ("am", "አማርኛ"),
    ("ar", "العربية"),
    ("he", "עברית"),
    ("fa", "فارسی"),
    ("ur", "اردو"),
    ("my", "မြန်မာ"),
    ("km", "ខ្មែរ"),
    ("lo", "ລາວ"),
    ("si", "සිංහල"),
    ("hy", "Հայերեն"),
    ("mn", "Монгол"),
    ("uz", "Oʻzbek"),
    ("ky", "Кыргызча"),
    ("eu", "Euskara"),
    ("gl", "Galego"),
    ("be", "Беларуская"),
    ("ru", "Русский"),
    ("rm", "Rumantsch"),
]

RTL_PAGE_LANGUAGES: frozenset[str] = frozenset({"ar", "he", "fa", "ur"})

SECTIONS = [
    "",
    "windows",
    "microsoft-store",
    "macos",
    "ubuntu",
    "debian",
    "kali",
    "opensuse",
    "fedora",
    "almalinux",
    "freebsd",
    "netbsd",
    "openbsd",
]

# Full UI copy for the 15 newly added languages
NEW_LANG_COPY: dict[str, dict[str, str]] = {
    "th": {
        "skip": "ข้ามไปยังเนื้อหา",
        "lang_label": "ภาษา",
        "home": "หน้าแรก",
        "home_title": "Folimeld | แก้ไขหน้า PDF พร้อมภาพตัวอย่าง",
        "home_lede": "แก้ไขหน้า PDF พร้อมภาพตัวอย่าง",
        "home_desc": "จัดเรียง หมุน แทรก และลบหน้า PDF บนอุปกรณ์ของคุณ หรือสร้าง PDF จากโฟลเดอร์รูปภาพ",
        "store_heading": "สำหรับการใช้งานประจำวันบน Windows",
        "store_body": "Folimeld 1.0.12.0 สำหรับ Windows 11 (x64 และ ARM64) พร้อมให้ใช้งานบน Microsoft Store แล้ว",
        "store_source": "ซอร์สโค้ดสำหรับแพ็กเกจ Store",
        "store_page_label": "Microsoft Store · ไทย",
        "downloads_heading": "ค้นหาดาวน์โหลดที่เหมาะสม",
        "downloads_body": "ส่วนติดต่อผู้ใช้ของ Folimeld 0.7.0 รองรับ 75 ภาษา แพ็กเกจ GitHub สำหรับ Windows, Linux และ BSD เป็นเวอร์ชันพรีวิว ส่วน macOS ติดตั้งผ่าน Homebrew",
        "samples": "ไฟล์ PDF ตัวอย่าง",
        "contact": "ติดต่อ",
        "win_lede": "สำหรับ Windows 11 (x64 และ ARM64) มีทั้งเวอร์ชัน Microsoft Store และเวอร์ชันพรีวิวแยกบน GitHub",
        "downloads": "ดาวน์โหลด",
        "source_checksums": "ซอร์สโค้ดและเช็กซัม",
        "guide_en": "คู่มือภาษาอังกฤษ",
        "install_limits": "การติดตั้งและข้อจำกัด",
        "win_install_intro": "เลือกแพ็กเกจให้ตรงกับ CPU ของคุณในหน้า Release และตรวจสอบ SHA-256 ก่อนติดตั้ง",
        "limits_note": "ผลการทดสอบใช้ได้กับระบบปฏิบัติการและสถาปัตยกรรมที่ระบุไว้ โปรดสำรองการตั้งค่าและเอกสารก่อนอัปเดต",
        "ms_lede": "ติดตั้งและอัปเดต Folimeld ผ่าน Microsoft Store ไฟล์ PDF และรูปภาพจะถูกประมวลผลบนอุปกรณ์ของคุณ",
        "privacy": "ความเป็นส่วนตัว",
        "ms_step1": "Microsoft Store → Folimeld → ติดตั้ง",
        "ms_step2": "เมนูเริ่ม → Folimeld",
        "ms_step3": "Microsoft Store → คลัง → การอัปเดต",
        "macos_lede": "สำหรับ Apple Silicon บน macOS 15 ขึ้นไป ติดตั้งและเรียกใช้งานผ่าน Terminal:",
        "previews": "เวอร์ชันพรีวิว",
        "preview_intro": "เลือกแพ็กเกจให้ตรงกับระบบปฏิบัติการและ CPU ของคุณ ดูวิธีติดตั้ง ขอบเขตการทดสอบ ซอร์สโค้ด และ SHA-256 ในหน้า Release",
        "pkg_install_intro": "เลือกแพ็กเกจให้ตรงกับ CPU ของคุณในหน้า Release และตรวจสอบ SHA-256 ก่อนติดตั้ง แทนที่ PACKAGE ด้วยชื่อไฟล์ที่ดาวน์โหลด และตรวจสอบไลบรารีที่ต้องใช้ในหน้า Release",
        "openbsd_install_intro": "เลือกแพ็กเกจให้ตรงกับ CPU ของคุณในหน้า Release และตรวจสอบ SHA-256 ก่อนติดตั้ง",
        "pkg_placeholder": "PACKAGE",
    },
    "hi": {
        "skip": "मुख्य सामग्री पर जाएँ",
        "lang_label": "भाषा",
        "home": "होम",
        "home_title": "Folimeld | पूर्वावलोकन के साथ PDF पृष्ठ संपादित करें",
        "home_lede": "पूर्वावलोकन के साथ PDF पृष्ठ संपादित करें",
        "home_desc": "अपने डिवाइस पर PDF पृष्ठों को पुनर्व्यवस्थित करें, घुमाएँ, जोड़ें और हटाएँ, या चित्र फ़ोल्डर से PDF बनाएँ।",
        "store_heading": "Windows पर दैनिक उपयोग के लिए",
        "store_body": "Windows 11 (x64 और ARM64) के लिए Folimeld 1.0.12.0 Microsoft Store पर उपलब्ध है।",
        "store_source": "Store पैकेज का स्रोत कोड",
        "store_page_label": "Microsoft Store · हिन्दी",
        "downloads_heading": "उपयुक्त डाउनलोड चुनें",
        "downloads_body": "Folimeld 0.7.0 का यूज़र इंटरफ़ेस 75 भाषाओं का समर्थन करता है। Windows, Linux और BSD के लिए GitHub पैकेज पूर्वावलोकन संस्करण हैं। macOS पर Homebrew के माध्यम से इंस्टॉल करें।",
        "samples": "नमूना PDF",
        "contact": "संपर्क",
        "win_lede": "Windows 11 (x64 और ARM64) के लिए Microsoft Store संस्करण और अलग GitHub पूर्वावलोकन उपलब्ध हैं।",
        "downloads": "डाउनलोड",
        "source_checksums": "स्रोत कोड और चेकसम",
        "guide_en": "अंग्रेज़ी में मार्गदर्शिका",
        "install_limits": "इंस्टॉलेशन और सीमाएँ",
        "win_install_intro": "Release पृष्ठ पर अपने CPU के अनुरूप पैकेज चुनें और इंस्टॉल करने से पहले SHA-256 सत्यापित करें।",
        "limits_note": "परीक्षण परिणाम वहाँ उल्लिखित सिस्टम और आर्किटेक्चर पर लागू होते हैं। अपडेट से पहले सेटिंग्स और दस्तावेज़ों का बैकअप लें।",
        "ms_lede": "Microsoft Store से Folimeld इंस्टॉल और अपडेट करें। PDF फ़ाइलें और चित्र आपके डिवाइस पर ही संसाधित होते हैं।",
        "privacy": "गोपनीयता",
        "ms_step1": "Microsoft Store → Folimeld → इंस्टॉल करें",
        "ms_step2": "स्टार्ट मेनू → Folimeld",
        "ms_step3": "Microsoft Store → लाइब्रेरी → अपडेट",
        "macos_lede": "macOS 15 या नए पर Apple Silicon के लिए। Terminal में इंस्टॉल और लॉन्च करें:",
        "previews": "पूर्वावलोकन संस्करण",
        "preview_intro": "अपने OS और CPU के अनुरूप पैकेज चुनें। इंस्टॉलेशन, परीक्षण दायरे, स्रोत कोड और SHA-256 के लिए प्रत्येक Release देखें।",
        "pkg_install_intro": "Release में अपने CPU के अनुरूप पैकेज चुनें और इंस्टॉल करने से पहले SHA-256 सत्यापित करें। PACKAGE को डाउनलोड की गई फ़ाइल के नाम से बदलें और Release में निर्भरताएँ देखें।",
        "openbsd_install_intro": "Release में अपने CPU के अनुरूप पैकेज चुनें और इंस्टॉल करने से पहले SHA-256 सत्यापित करें।",
        "pkg_placeholder": "PACKAGE",
    },
    "pl": {
        "skip": "Przejdź do treści",
        "lang_label": "Język",
        "home": "Strona główna",
        "home_title": "Folimeld | Edytuj strony PDF z podglądem",
        "home_lede": "Edytuj strony PDF z podglądem",
        "home_desc": "Zmieniaj kolejność, obracaj, wstawiaj i usuwaj strony PDF na swoim urządzeniu lub twórz pliki PDF z folderu obrazów.",
        "store_heading": "Do codziennej pracy w Windows",
        "store_body": "Folimeld 1.0.12.0 dla Windows 11 (x64 i ARM64) jest dostępny w Microsoft Store.",
        "store_source": "Kod źródłowy pakietu Store",
        "store_page_label": "Microsoft Store · Polski",
        "downloads_heading": "Wybierz odpowiednie pobranie",
        "downloads_body": "Interfejs Folimeld 0.7.0 obsługuje 75 języków. Pakiety GitHub dla Windows, Linux i BSD są wersjami poglądowymi. W macOS instalacja odbywa się przez Homebrew.",
        "samples": "Przykładowe PDF",
        "contact": "Kontakt",
        "win_lede": "Dla Windows 11 (x64 i ARM64) dostępna jest edycja Microsoft Store oraz osobne wersje poglądowe na GitHub.",
        "downloads": "Pobieranie",
        "source_checksums": "Kod źródłowy i sumy kontrolne",
        "guide_en": "Instrukcja po angielsku",
        "install_limits": "Instalacja i ograniczenia",
        "win_install_intro": "Wybierz w Release pakiet dla swojego procesora i sprawdź sumę SHA-256 przed instalacją.",
        "limits_note": "Wyniki testów dotyczą wymienionych tam systemów i architektur. Przed aktualizacją utwórz kopię zapasową ustawień i dokumentów.",
        "ms_lede": "Instaluj i aktualizuj Folimeld przez Microsoft Store. Pliki PDF i obrazy są przetwarzane lokalnie na Twoim urządzeniu.",
        "privacy": "Prywatność",
        "ms_step1": "Microsoft Store → Folimeld → Zainstaluj",
        "ms_step2": "Menu Start → Folimeld",
        "ms_step3": "Microsoft Store → Biblioteka → Aktualizacje",
        "macos_lede": "Dla Apple Silicon od macOS 15. Instalacja i uruchomienie w Terminalu:",
        "previews": "Wersje poglądowe",
        "preview_intro": "Wybierz pakiet dla swojego systemu i procesora. Instrukcje instalacji, zakres testów, kod źródłowy i SHA-256 znajdują się w danym Release.",
        "pkg_install_intro": "Wybierz w Release pakiet dla swojego procesora i sprawdź SHA-256 przed instalacją. Zastąp PAKIET nazwą pobranego pliku i sprawdź zależności w Release.",
        "openbsd_install_intro": "Wybierz w Release pakiet dla swojego procesora i sprawdź SHA-256 przed instalacją.",
        "pkg_placeholder": "PAKIET",
    },
    "nl": {
        "skip": "Ga naar inhoud",
        "lang_label": "Taal",
        "home": "Startpagina",
        "home_title": "Folimeld | PDF-pagina's bewerken met voorbeeld",
        "home_lede": "PDF-pagina's bewerken met voorbeeld",
        "home_desc": "Herschik, draai, voeg in en verwijder PDF-pagina's op uw apparaat, of maak een PDF vanuit een afbeeldingenmap.",
        "store_heading": "Voor dagelijks gebruik op Windows",
        "store_body": "Folimeld 1.0.12.0 voor Windows 11 (x64 en ARM64) is beschikbaar in de Microsoft Store.",
        "store_source": "Broncode voor het Store-pakket",
        "store_page_label": "Microsoft Store · Nederlands",
        "downloads_heading": "Vind de juiste download",
        "downloads_body": "De gebruikersinterface van Folimeld 0.7.0 ondersteunt 75 talen. GitHub-pakketten voor Windows, Linux en BSD zijn voorvertoningen. Op macOS installeert u via Homebrew.",
        "samples": "Voorbeeld-PDF's",
        "contact": "Contact",
        "win_lede": "Voor Windows 11 (x64 en ARM64) zijn een Microsoft Store-editie en afzonderlijke GitHub-voorvertoningen beschikbaar.",
        "downloads": "Downloads",
        "source_checksums": "Broncode en controlesommen",
        "guide_en": "Handleiding in het Engels",
        "install_limits": "Installatie en beperkingen",
        "win_install_intro": "Kies in de Release het pakket voor uw CPU en controleer de SHA-256 vóór installatie.",
        "limits_note": "Testresultaten gelden voor de daar genoemde systemen en architecturen. Maak een back-up van instellingen en documenten vóór een update.",
        "ms_lede": "Installeer en werk Folimeld bij via de Microsoft Store. PDF-bestanden en afbeeldingen worden op uw apparaat verwerkt.",
        "privacy": "Privacy",
        "ms_step1": "Microsoft Store → Folimeld → Installeren",
        "ms_step2": "Startmenu → Folimeld",
        "ms_step3": "Microsoft Store → Bibliotheek → Updates",
        "macos_lede": "Voor Apple Silicon vanaf macOS 15. Installeren en starten in Terminal:",
        "previews": "Voorvertoningen",
        "preview_intro": "Kies het pakket voor uw besturingssysteem en CPU. Zie elke Release voor installatie, testbereik, broncode en SHA-256.",
        "pkg_install_intro": "Kies in de Release het pakket voor uw CPU en controleer de SHA-256 vóór installatie. Vervang PAKKET door de bestandsnaam en raadpleeg de afhankelijkheden in de Release.",
        "openbsd_install_intro": "Kies in de Release het pakket voor uw CPU en controleer de SHA-256 vóór installatie.",
        "pkg_placeholder": "PAKKET",
    },
    "sv": {
        "skip": "Hoppa till innehåll",
        "lang_label": "Språk",
        "home": "Startsida",
        "home_title": "Folimeld | Redigera PDF-sidor med förhandsgranskning",
        "home_lede": "Redigera PDF-sidor med förhandsgranskning",
        "home_desc": "Ändra ordning, rotera, infoga och ta bort PDF-sidor på din enhet, eller skapa en PDF från en bildmapp.",
        "store_heading": "För vardagsbruk i Windows",
        "store_body": "Folimeld 1.0.12.0 för Windows 11 (x64 och ARM64) finns i Microsoft Store.",
        "store_source": "Källkod för Store-paketet",
        "store_page_label": "Microsoft Store · Svenska",
        "downloads_heading": "Hitta rätt nedladdning",
        "downloads_body": "Gränssnittet i Folimeld 0.7.0 stöder 75 språk. GitHub-paketen för Windows, Linux och BSD är förhandsversioner. På macOS installeras appen via Homebrew.",
        "samples": "Exempel-PDF:er",
        "contact": "Kontakt",
        "win_lede": "För Windows 11 (x64 och ARM64) finns en Microsoft Store-utgåva och separata förhandsversioner på GitHub.",
        "downloads": "Nedladdningar",
        "source_checksums": "Källkod och kontrollsummor",
        "guide_en": "Guide på engelska",
        "install_limits": "Installation och begränsningar",
        "win_install_intro": "Välj paketet för din CPU i respektive Release och kontrollera SHA-256 före installation.",
        "limits_note": "Testresultaten gäller de system och arkitekturer som anges där. Säkerhetskopiera inställningar och dokument före uppdatering.",
        "ms_lede": "Installera och uppdatera Folimeld via Microsoft Store. PDF-filer och bilder bearbetas lokalt på din enhet.",
        "privacy": "Integritet",
        "ms_step1": "Microsoft Store → Folimeld → Installera",
        "ms_step2": "Startmenyn → Folimeld",
        "ms_step3": "Microsoft Store → Bibliotek → Uppdateringar",
        "macos_lede": "För Apple Silicon från macOS 15. Installera och starta i Terminal:",
        "previews": "Förhandsversioner",
        "preview_intro": "Välj paketet för ditt operativsystem och din CPU. Se respektive Release för installation, testomfattning, källkod och SHA-256.",
        "pkg_install_intro": "Välj paketet för din CPU i Release och kontrollera SHA-256 före installation. Ersätt PAKET med filnamnet och kontrollera beroenden i Release.",
        "openbsd_install_intro": "Välj paketet för din CPU i Release och kontrollera SHA-256 före installation.",
        "pkg_placeholder": "PAKET",
    },
    "cs": {
        "skip": "Přejít na obsah",
        "lang_label": "Jazyk",
        "home": "Úvodní stránka",
        "home_title": "Folimeld | Úprava stránek PDF s náhledem",
        "home_lede": "Úprava stránek PDF s náhledem",
        "home_desc": "Přesouvejte, otáčejte, vkládejte a odstraňujte stránky PDF na svém zařízení nebo vytvořte PDF ze složky obrázků.",
        "store_heading": "Pro každodenní práci ve Windows",
        "store_body": "Folimeld 1.0.12.0 pro Windows 11 (x64 a ARM64) je k dispozici v Microsoft Store.",
        "store_source": "Zdrojový kód pro balíček Store",
        "store_page_label": "Microsoft Store · Čeština",
        "downloads_heading": "Vyberte správné stažení",
        "downloads_body": "Rozhraní Folimeld 0.7.0 podporuje 75 jazyků. Balíčky na GitHubu pro Windows, Linux a BSD jsou náhledové verze. Na macOS se instaluje přes Homebrew.",
        "samples": "Ukázkové PDF",
        "contact": "Kontakt",
        "win_lede": "Pro Windows 11 (x64 a ARM64) je k dispozici edice Microsoft Store i samostatné náhledy na GitHubu.",
        "downloads": "Ke stažení",
        "source_checksums": "Zdrojový kód a kontrolní součty",
        "guide_en": "Návod v angličtině",
        "install_limits": "Instalace a omezení",
        "win_install_intro": "Vyberte v Release balíček pro váš procesor a před instalací ověřte SHA-256.",
        "limits_note": "Výsledky testů platí pro tam uvedené systémy a architektury. Před aktualizací zálohujte nastavení a dokumenty.",
        "ms_lede": "Nainstalujte a aktualizujte Folimeld z Microsoft Store. Soubory PDF a obrázky se zpracovávají na vašem zařízení.",
        "privacy": "Ochrana soukromí",
        "ms_step1": "Microsoft Store → Folimeld → Nainstalovat",
        "ms_step2": "Nabídka Start → Folimeld",
        "ms_step3": "Microsoft Store → Knihovna → Aktualizace",
        "macos_lede": "Pro Apple Silicon od macOS 15. Instalace a spuštění v Terminálu:",
        "previews": "Náhledové verze",
        "preview_intro": "Vyberte balíček pro svůj systém a procesor. Pokyny k instalaci, rozsah testů, zdrojový kód a SHA-256 najdete v příslušném Release.",
        "pkg_install_intro": "Vyberte v Release balíček pro váš procesor a před instalací ověřte SHA-256. Nahraďte BALICEK názvem staženého souboru a zkontrolujte závislosti v Release.",
        "openbsd_install_intro": "Vyberte v Release balíček pro váš procesor a před instalací ověřte SHA-256.",
        "pkg_placeholder": "BALICEK",
    },
    "hu": {
        "skip": "Ugrás a tartalomhoz",
        "lang_label": "Nyelv",
        "home": "Kezdőlap",
        "home_title": "Folimeld | PDF-oldalak szerkesztése előnézettel",
        "home_lede": "PDF-oldalak szerkesztése előnézettel",
        "home_desc": "Rendezze át, forgassa, szúrja be és törölje a PDF-oldalakat az eszközén, vagy hozzon létre PDF-et képmappából.",
        "store_heading": "Mindennapi használatra Windows alatt",
        "store_body": "A Windows 11-hez (x64 és ARM64) készült Folimeld 1.0.12.0 elérhető a Microsoft Store-ban.",
        "store_source": "A Store-csomag forráskódja",
        "store_page_label": "Microsoft Store · Magyar",
        "downloads_heading": "Megfelelő letöltés keresése",
        "downloads_body": "A Folimeld 0.7.0 kezelőfelülete 75 nyelvet támogat. A Windows, Linux és BSD GitHub-csomagok előnézeti kiadások. macOS alatt Homebrew segítségével telepíthető.",
        "samples": "Minta PDF-ek",
        "contact": "Kapcsolat",
        "win_lede": "Windows 11-hez (x64 és ARM64) Microsoft Store-kiadás és külön GitHub-előnézetek érhetők el.",
        "downloads": "Letöltések",
        "source_checksums": "Forráskód és ellenőrzőösszegek",
        "guide_en": "Útmutató angolul",
        "install_limits": "Telepítés és korlátok",
        "win_install_intro": "Válassza ki a Release-ben a CPU-jának megfelelő csomagot, és telepítés előtt ellenőrizze az SHA-256 összeget.",
        "limits_note": "A teszteredmények az ott megadott rendszerekre és architektúrákra vonatkoznak. Frissítés előtt készítsen biztonsági mentést a beállításokról és dokumentumokról.",
        "ms_lede": "Telepítse és frissítse a Folimeldet a Microsoft Store-ból. A PDF-ek és képek az eszközén kerülnek feldolgozásra.",
        "privacy": "Adatvédelem",
        "ms_step1": "Microsoft Store → Folimeld → Telepítés",
        "ms_step2": "Start menü → Folimeld",
        "ms_step3": "Microsoft Store → Könyvtár → Frissítések",
        "macos_lede": "Apple Siliconhoz macOS 15-től. Telepítés és indítás a Terminálban:",
        "previews": "Előnézeti kiadások",
        "preview_intro": "Válassza ki a rendszerének és CPU-jának megfelelő csomagot. A telepítési útmutatót, tesztkört, forráskódot és SHA-256-ot az adott Release tartalmazza.",
        "pkg_install_intro": "Válassza ki a Release-ben a CPU-jának megfelelő csomagot, és telepítés előtt ellenőrizze az SHA-256 összeget. Cserélje le a CSOMAG nevet a letöltött fájl nevére, és tekintse át a függőségeket.",
        "openbsd_install_intro": "Válassza ki a Release-ben a CPU-jának megfelelő csomagot, és telepítés előtt ellenőrizze az SHA-256 összeget.",
        "pkg_placeholder": "CSOMAG",
    },
    "ro": {
        "skip": "Sari la conținut",
        "lang_label": "Limbă",
        "home": "Acasă",
        "home_title": "Folimeld | Editează pagini PDF cu previzualizare",
        "home_lede": "Editează pagini PDF cu previzualizare",
        "home_desc": "Reordonați, rotiți, inserați și ștergeți pagini PDF pe dispozitivul dvs. sau creați un PDF dintr-un folder cu imagini.",
        "store_heading": "Pentru utilizare zilnică pe Windows",
        "store_body": "Folimeld 1.0.12.0 pentru Windows 11 (x64 și ARM64) este disponibil în Microsoft Store.",
        "store_source": "Cod sursă pentru pachetul Store",
        "store_page_label": "Microsoft Store · Română",
        "downloads_heading": "Găsiți descărcarea potrivită",
        "downloads_body": "Interfața Folimeld 0.7.0 acceptă 75 de limbi. Pachetele GitHub pentru Windows, Linux și BSD sunt versiuni de previzualizare. Pe macOS se instalează prin Homebrew.",
        "samples": "PDF-uri de probă",
        "contact": "Contact",
        "win_lede": "Pentru Windows 11 (x64 și ARM64) sunt disponibile ediția Microsoft Store și versiuni separate de previzualizare pe GitHub.",
        "downloads": "Descărcări",
        "source_checksums": "Cod sursă și sume de control",
        "guide_en": "Ghid în limba engleză",
        "install_limits": "Instalare și limitări",
        "win_install_intro": "Alegeți din Release pachetul pentru procesorul dvs. și verificați SHA-256 înainte de instalare.",
        "limits_note": "Rezultatele testelor se aplică sistemelor și arhitecturilor menționate acolo. Faceți o copie de rezervă a setărilor și documentelor înainte de actualizare.",
        "ms_lede": "Instalați și actualizați Folimeld din Microsoft Store. Fișierele PDF și imaginile sunt procesate pe dispozitivul dvs.",
        "privacy": "Confidențialitate",
        "ms_step1": "Microsoft Store → Folimeld → Instalare",
        "ms_step2": "Meniul Start → Folimeld",
        "ms_step3": "Microsoft Store → Bibliotecă → Actualizări",
        "macos_lede": "Pentru Apple Silicon de la macOS 15. Instalare și pornire în Terminal:",
        "previews": "Versiuni de previzualizare",
        "preview_intro": "Alegeți pachetul pentru sistemul de operare și procesorul dvs. Consultați fiecare Release pentru instalare, acoperirea testelor, codul sursă și SHA-256.",
        "pkg_install_intro": "Alegeți din Release pachetul pentru procesorul dvs. și verificați SHA-256 înainte de instalare. Înlocuiți PACHET cu numele fișierului descărcat și verificați dependențele în Release.",
        "openbsd_install_intro": "Alegeți din Release pachetul pentru procesorul dvs. și verificați SHA-256 înainte de instalare.",
        "pkg_placeholder": "PACHET",
    },
    "el": {
        "skip": "Μετάβαση στο περιεχόμενο",
        "lang_label": "Γλώσσα",
        "home": "Αρχική",
        "home_title": "Folimeld | Επεξεργασία σελίδων PDF με προεπισκόπηση",
        "home_lede": "Επεξεργασία σελίδων PDF με προεπισκόπηση",
        "home_desc": "Αναδιατάξτε, περιστρέψτε, εισαγάγετε και διαγράψτε σελίδες PDF στη συσκευή σας ή δημιουργήστε PDF από φάκελο εικόνων.",
        "store_heading": "Για καθημερινή χρήση στα Windows",
        "store_body": "Το Folimeld 1.0.12.0 για Windows 11 (x64 και ARM64) είναι διαθέσιμο στο Microsoft Store.",
        "store_source": "Πηγαίος κώδικας πακέτου Store",
        "store_page_label": "Microsoft Store · Ελληνικά",
        "downloads_heading": "Βρείτε την κατάλληλη λήψη",
        "downloads_body": "Η διεπαφή του Folimeld 0.7.0 υποστηρίζει 75 γλώσσες. Τα πακέτα GitHub για Windows, Linux και BSD είναι προεπισκοπήσεις. Στο macOS η εγκατάσταση γίνεται μέσω Homebrew.",
        "samples": "Δείγματα PDF",
        "contact": "Επικοινωνία",
        "win_lede": "Για Windows 11 (x64 και ARM64) διατίθενται η έκδοση Microsoft Store και ξεχωριστές προεπισκοπήσεις στο GitHub.",
        "downloads": "Λήψεις",
        "source_checksums": "Πηγαίος κώδικας και αθροίσματα ελέγχου",
        "guide_en": "Οδηγίες στα αγγλικά",
        "install_limits": "Εγκατάσταση και περιορισμοί",
        "win_install_intro": "Επιλέξτε στο Release το πακέτο για τον επεξεργαστή σας και επαληθεύστε το SHA-256 πριν την εγκατάσταση.",
        "limits_note": "Τα αποτελέσματα δοκιμών ισχύουν για τα συστήματα και τις αρχιτεκτονικές που αναφέρονται εκεί. Δημιουργήστε αντίγραφο ασφαλείας ρυθμίσεων και εγγράφων πριν την ενημέρωση.",
        "ms_lede": "Εγκαταστήστε και ενημερώστε το Folimeld από το Microsoft Store. Τα PDF και οι εικόνες επεξεργάζονται τοπικά στη συσκευή σας.",
        "privacy": "Απόρρητο",
        "ms_step1": "Microsoft Store → Folimeld → Εγκατάσταση",
        "ms_step2": "Μενού Έναρξη → Folimeld",
        "ms_step3": "Microsoft Store → Βιβλιοθήκη → Ενημερώσεις",
        "macos_lede": "Για Apple Silicon από macOS 15 και νεότερο. Εγκατάσταση και εκκίνηση στο Terminal:",
        "previews": "Προεπισκοπήσεις",
        "preview_intro": "Επιλέξτε το πακέτο για το λειτουργικό σύστημα και τον επεξεργαστή σας. Δείτε κάθε Release για εγκατάσταση, δοκιμές, πηγαίο κώδικα και SHA-256.",
        "pkg_install_intro": "Επιλέξτε στο Release το πακέτο για τον επεξεργαστή σας και επαληθεύστε το SHA-256 πριν την εγκατάσταση. Αντικαταστήστε το PACKAGE με το όνομα του αρχείου και ελέγξτε τις εξαρτήσεις στο Release.",
        "openbsd_install_intro": "Επιλέξτε στο Release το πακέτο για τον επεξεργαστή σας και επαληθεύστε το SHA-256 πριν την εγκατάσταση.",
        "pkg_placeholder": "PACKAGE",
    },
    "da": {
        "skip": "Spring til indhold",
        "lang_label": "Sprog",
        "home": "Startside",
        "home_title": "Folimeld | Rediger PDF-sider med forhåndsvisning",
        "home_lede": "Rediger PDF-sider med forhåndsvisning",
        "home_desc": "Omarranger, roter, indsæt og slet PDF-sider på din enhed, eller opret en PDF fra en billedmappe.",
        "store_heading": "Til daglig brug i Windows",
        "store_body": "Folimeld 1.0.12.0 til Windows 11 (x64 og ARM64) er tilgængelig i Microsoft Store.",
        "store_source": "Kildekode til Store-pakken",
        "store_page_label": "Microsoft Store · Dansk",
        "downloads_heading": "Find den rette download",
        "downloads_body": "Brugerfladen i Folimeld 0.7.0 understøtter 75 sprog. GitHub-pakkerne til Windows, Linux og BSD er forhåndsversioner. På macOS installeres via Homebrew.",
        "samples": "Prøve-PDF'er",
        "contact": "Kontakt",
        "win_lede": "Til Windows 11 (x64 og ARM64) findes en Microsoft Store-udgave samt separate GitHub-forhåndsversioner.",
        "downloads": "Downloads",
        "source_checksums": "Kildekode og kontrolsummer",
        "guide_en": "Vejledning på engelsk",
        "install_limits": "Installation og begrænsninger",
        "win_install_intro": "Vælg pakken til din CPU i Release og kontroller SHA-256 før installation.",
        "limits_note": "Testresultater gælder de nævnte systemer og arkitekturer. Tag sikkerhedskopi af indstillinger og dokumenter før opdatering.",
        "ms_lede": "Installer og opdater Folimeld via Microsoft Store. PDF-filer og billeder behandles lokalt på din enhed.",
        "privacy": "Privatliv",
        "ms_step1": "Microsoft Store → Folimeld → Installer",
        "ms_step2": "Startmenu → Folimeld",
        "ms_step3": "Microsoft Store → Bibliotek → Opdateringer",
        "macos_lede": "Til Apple Silicon fra macOS 15. Installation og start i Terminal:",
        "previews": "Forhåndsversioner",
        "preview_intro": "Vælg pakken til dit operativsystem og din CPU. Se hvert Release for installation, testomfang, kildekode og SHA-256.",
        "pkg_install_intro": "Vælg pakken til din CPU i Release og kontroller SHA-256 før installation. Erstat PAKKE med filnavnet og tjek afhængigheder i Release.",
        "openbsd_install_intro": "Vælg pakken til din CPU i Release og kontroller SHA-256 før installation.",
        "pkg_placeholder": "PAKKE",
    },
    "nb": {
        "skip": "Hopp til innhold",
        "lang_label": "Språk",
        "home": "Hjem",
        "home_title": "Folimeld | Rediger PDF-sider med forhåndsvisning",
        "home_lede": "Rediger PDF-sider med forhåndsvisning",
        "home_desc": "Omorganiser, roter, sett inn og slett PDF-sider på enheten din, eller opprett en PDF fra en bildemappe.",
        "store_heading": "Til daglig bruk i Windows",
        "store_body": "Folimeld 1.0.12.0 for Windows 11 (x64 og ARM64) er tilgjengelig i Microsoft Store.",
        "store_source": "Kildekode for Store-pakken",
        "store_page_label": "Microsoft Store · Norsk bokmål",
        "downloads_heading": "Finn riktig nedlasting",
        "downloads_body": "Brukergrensesnittet i Folimeld 0.7.0 støtter 75 språk. GitHub-pakkene for Windows, Linux og BSD er forhåndsversjoner. På macOS installeres appen via Homebrew.",
        "samples": "Prøve-PDF-er",
        "contact": "Kontakt",
        "win_lede": "For Windows 11 (x64 og ARM64) finnes en Microsoft Store-utgave og separate forhåndsversjoner på GitHub.",
        "downloads": "Nedlastinger",
        "source_checksums": "Kildekode og sjekksummer",
        "guide_en": "Veiledning på engelsk",
        "install_limits": "Installasjon og begrensninger",
        "win_install_intro": "Velg pakken for din CPU i Release og kontroller SHA-256 før installasjon.",
        "limits_note": "Testresultater gjelder for systemene og arkitekturene som er nevnt der. Ta sikkerhetskopi av innstillinger og dokumenter før oppdatering.",
        "ms_lede": "Installer og oppdater Folimeld via Microsoft Store. PDF-filer og bilder behandles på enheten din.",
        "privacy": "Personvern",
        "ms_step1": "Microsoft Store → Folimeld → Installer",
        "ms_step2": "Startmeny → Folimeld",
        "ms_step3": "Microsoft Store → Bibliotek → Oppdateringer",
        "macos_lede": "For Apple Silicon fra macOS 15. Installasjon og oppstart i Terminal:",
        "previews": "Forhåndsversjoner",
        "preview_intro": "Velg pakken for ditt operativsystem og din CPU. Se hvert Release for installasjon, testomfang, kildekode og SHA-256.",
        "pkg_install_intro": "Velg pakken for din CPU i Release og kontroller SHA-256 før installasjon. Erstatt PAKKE med filnavnet og sjekk avhengigheter i Release.",
        "openbsd_install_intro": "Velg pakken for din CPU i Release og kontroller SHA-256 før installasjon.",
        "pkg_placeholder": "PAKKE",
    },
    "fi": {
        "skip": "Siirry sisältöön",
        "lang_label": "Kieli",
        "home": "Etusivu",
        "home_title": "Folimeld | Muokkaa PDF-sivuja esikatselun avulla",
        "home_lede": "Muokkaa PDF-sivuja esikatselun avulla",
        "home_desc": "Järjestä, kierrä, lisää ja poista PDF-sivuja laitteellasi tai luo PDF kuvakansiosta.",
        "store_heading": "Päivittäiseen käyttöön Windowsissa",
        "store_body": "Folimeld 1.0.12.0 Windows 11:lle (x64 ja ARM64) on saatavilla Microsoft Storessa.",
        "store_source": "Store-paketin lähdekoodi",
        "store_page_label": "Microsoft Store · Suomi",
        "downloads_heading": "Valitse sopiva lataus",
        "downloads_body": "Folimeld 0.7.0:n käyttöliittymä tukee 75 kieltä. Windowsin, Linuxin ja BSD:n GitHub-paketit ovat esiversioita. macOS:ssä asennus tapahtuu Homebrew'n kautta.",
        "samples": "Näyte-PDF:t",
        "contact": "Yhteystiedot",
        "win_lede": "Windows 11:lle (x64 ja ARM64) on saatavilla Microsoft Store -versio sekä erillisiä GitHub-esiversioita.",
        "downloads": "Lataukset",
        "source_checksums": "Lähdekoodi ja tarkistussummat",
        "guide_en": "Ohje englanniksi",
        "install_limits": "Asennus ja rajoitukset",
        "win_install_intro": "Valitse Release-sivulta suorittimellesi sopiva paketti ja tarkista SHA-256 ennen asennusta.",
        "limits_note": "Testitulokset koskevat siellä mainittuja järjestelmiä ja arkkitehtuureja. Varmuuskopioi asetukset ja asiakirjat ennen päivitystä.",
        "ms_lede": "Asenna ja päivitä Folimeld Microsoft Storesta. PDF-tiedostot ja kuvat käsitellään laitteellasi.",
        "privacy": "Tietosuoja",
        "ms_step1": "Microsoft Store → Folimeld → Asenna",
        "ms_step2": "Käynnistä-valikko → Folimeld",
        "ms_step3": "Microsoft Store → Kirjasto → Päivitykset",
        "macos_lede": "Apple Siliconille macOS 15:stä alkaen. Asennus ja käynnistys Päätteessä:",
        "previews": "Esiversiot",
        "preview_intro": "Valitse käyttöjärjestelmällesi ja suorittimellesi sopiva paketti. Katso asennusohjeet, testikattavuus, lähdekoodi ja SHA-256 kustakin Releasesta.",
        "pkg_install_intro": "Valitse Releasesta suorittimellesi sopiva paketti ja tarkista SHA-256 ennen asennusta. Korvaa PAKETTI ladatun tiedoston nimellä ja tarkista riippuvuudet Releasesta.",
        "openbsd_install_intro": "Valitse Releasesta suorittimellesi sopiva paketti ja tarkista SHA-256 ennen asennusta.",
        "pkg_placeholder": "PAKETTI",
    },
    "tr": {
        "skip": "İçeriğe geç",
        "lang_label": "Dil",
        "home": "Ana sayfa",
        "home_title": "Folimeld | Önizleme ile PDF sayfalarını düzenleyin",
        "home_lede": "Önizleme ile PDF sayfalarını düzenleyin",
        "home_desc": "Cihazınızda PDF sayfalarını yeniden sıralayın, döndürün, ekleyin ve silin veya bir resim klasöründen PDF oluşturun.",
        "store_heading": "Windows'ta günlük kullanım için",
        "store_body": "Windows 11 (x64 ve ARM64) için Folimeld 1.0.12.0, Microsoft Store'da mevcuttur.",
        "store_source": "Store paketi kaynak kodu",
        "store_page_label": "Microsoft Store · Türkçe",
        "downloads_heading": "Uygun indirmeyi bulun",
        "downloads_body": "Folimeld 0.7.0 arayüzü 75 dili destekler. Windows, Linux ve BSD için GitHub paketleri önizleme sürümleridir. macOS'ta Homebrew ile kurulur.",
        "samples": "Örnek PDF'ler",
        "contact": "İletişim",
        "win_lede": "Windows 11 (x64 ve ARM64) için Microsoft Store sürümü ve ayrı GitHub önizlemeleri mevcuttur.",
        "downloads": "İndirmeler",
        "source_checksums": "Kaynak kodu ve sağlama toplamları",
        "guide_en": "İngilizce kılavuz",
        "install_limits": "Kurulum ve sınırlar",
        "win_install_intro": "Release sayfasında işlemcinize uygun paketi seçin ve kurulumdan önce SHA-256 değerini doğrulayın.",
        "limits_note": "Test sonuçları orada belirtilen sistemler ve mimariler için geçerlidir. Güncellemeden önce ayarlarınızı ve belgelerinizi yedekleyin.",
        "ms_lede": "Folimeld'i Microsoft Store üzerinden kurun ve güncelleyin. PDF dosyaları ve resimler cihazınızda işlenir.",
        "privacy": "Gizlilik",
        "ms_step1": "Microsoft Store → Folimeld → Yükle",
        "ms_step2": "Başlat menüsü → Folimeld",
        "ms_step3": "Microsoft Store → Kitaplık → Güncellemeler",
        "macos_lede": "macOS 15 ve üzeri Apple Silicon için. Terminal'de kurulum ve başlatma:",
        "previews": "Önizleme sürümleri",
        "preview_intro": "İşletim sisteminize ve işlemcinize uygun paketi seçin. Kurulum, test kapsamı, kaynak kodu ve SHA-256 için ilgili Release sayfasına bakın.",
        "pkg_install_intro": "Release sayfasında işlemcinize uygun paketi seçin ve kurulumdan önce SHA-256 değerini doğrulayın. PAKET yerine indirdiğiniz dosya adını yazın ve bağımlılıkları kontrol edin.",
        "openbsd_install_intro": "Release sayfasında işlemcinize uygun paketi seçin ve kurulumdan önce SHA-256 değerini doğrulayın.",
        "pkg_placeholder": "PAKET",
    },
    "uk": {
        "skip": "Перейти до вмісту",
        "lang_label": "Мова",
        "home": "Головна",
        "home_title": "Folimeld | Редагування сторінок PDF із переглядом",
        "home_lede": "Редагування сторінок PDF із переглядом",
        "home_desc": "Упорядковуйте, повертайте, вставляйте й видаляйте сторінки PDF на вашому пристрої або створюйте PDF із папки зображень.",
        "store_heading": "Для щоденної роботи у Windows",
        "store_body": "Folimeld 1.0.12.0 для Windows 11 (x64 та ARM64) доступний у Microsoft Store.",
        "store_source": "Вихідний код пакета Store",
        "store_page_label": "Microsoft Store · Українська",
        "downloads_heading": "Знайти потрібне завантаження",
        "downloads_body": "Інтерфейс Folimeld 0.7.0 підтримує 75 мову. Пакети GitHub для Windows, Linux і BSD є попередніми версіями. На macOS встановлення виконується через Homebrew.",
        "samples": "Зразки PDF",
        "contact": "Контакт",
        "win_lede": "Для Windows 11 (x64 та ARM64) доступне видання Microsoft Store та окремі попередні версії на GitHub.",
        "downloads": "Завантаження",
        "source_checksums": "Вихідний код і контрольні суми",
        "guide_en": "Інструкція англійською",
        "install_limits": "Встановлення та обмеження",
        "win_install_intro": "Виберіть у Release пакет для вашого процесора та перевірте SHA-256 перед встановленням.",
        "limits_note": "Результати тестування стосуються зазначених там систем і архітектур. Перед оновленням збережіть резервну копію налаштувань і документів.",
        "ms_lede": "Встановлюйте та оновлюйте Folimeld через Microsoft Store. PDF-файли та зображення обробляються локально на вашому пристрої.",
        "privacy": "Конфіденційність",
        "ms_step1": "Microsoft Store → Folimeld → Установити",
        "ms_step2": "Меню Пуск → Folimeld",
        "ms_step3": "Microsoft Store → Бібліотека → Оновлення",
        "macos_lede": "Для Apple Silicon починаючи з macOS 15. Встановлення та запуск у Terminal:",
        "previews": "Попередні версії",
        "preview_intro": "Виберіть пакет для вашої ОС і процесора. Інструкції встановлення, обсяг тестування, вихідний код і SHA-256 дивіться у відповідному Release.",
        "pkg_install_intro": "Виберіть у Release пакет для вашого процесора та перевірте SHA-256 перед встановленням. Замініть PACKAGE на назву завантаженого файлу та перевірте залежності в Release.",
        "openbsd_install_intro": "Виберіть у Release пакет для вашого процесора та перевірте SHA-256 перед встановленням.",
        "pkg_placeholder": "PACKAGE",
    },
    "sk": {
        "skip": "Prejsť na obsah",
        "lang_label": "Jazyk",
        "home": "Domov",
        "home_title": "Folimeld | Úprava strán PDF s náhľadom",
        "home_lede": "Úprava strán PDF s náhľadom",
        "home_desc": "Presúvajte, otáčajte, vkladajte a odstraňujte strany PDF na svojom zariadení alebo vytvorte PDF z priečinka obrázkov.",
        "store_heading": "Na každodenné používanie vo Windows",
        "store_body": "Folimeld 1.0.12.0 pre Windows 11 (x64 a ARM64) je dostupný v Microsoft Store.",
        "store_source": "Zdrojový kód balíka Store",
        "store_page_label": "Microsoft Store · Slovenčina",
        "downloads_heading": "Vyberte vhodné stiahnutie",
        "downloads_body": "Rozhranie Folimeld 0.7.0 podporuje 75 jazykov. Balíky na GitHube pre Windows, Linux a BSD sú náhľadové verzie. Na macOS sa inštaluje cez Homebrew.",
        "samples": "Ukážkové PDF",
        "contact": "Kontakt",
        "win_lede": "Pre Windows 11 (x64 a ARM64) je dostupná edícia Microsoft Store aj samostatné náhľady na GitHube.",
        "downloads": "Na stiahnutie",
        "source_checksums": "Zdrojový kód a kontrolné súčty",
        "guide_en": "Návod v angličtine",
        "install_limits": "Inštalácia a obmedzenia",
        "win_install_intro": "Vyberte v Release balík pre váš procesor a pred inštaláciou overte SHA-256.",
        "limits_note": "Výsledky testov platia pre tam uvedené systémy a architektúry. Pred aktualizáciou zálohujte nastavenia a dokumenty.",
        "ms_lede": "Nainštalujte a aktualizujte Folimeld z Microsoft Store. Súbory PDF a obrázky sa spracúvajú na vašom zariadení.",
        "privacy": "Ochrana súkromia",
        "ms_step1": "Microsoft Store → Folimeld → Inštalovať",
        "ms_step2": "Ponuka Štart → Folimeld",
        "ms_step3": "Microsoft Store → Knižnica → Aktualizácie",
        "macos_lede": "Pre Apple Silicon od macOS 15. Inštalácia a spustenie v Termináli:",
        "previews": "Náhľadové verzie",
        "preview_intro": "Vyberte balík pre váš operačný systém a procesor. Pokyny k inštalácii, rozsah testov, zdrojový kód a SHA-256 nájdete v príslušnom Release.",
        "pkg_install_intro": "Vyberte v Release balík pre váš procesor a pred inštaláciou overte SHA-256. Nahraďte BALIK názvom stiahnutého súboru a skontrolujte závislosti v Release.",
        "openbsd_install_intro": "Vyberte v Release balík pre váš procesor a pred inštaláciou overte SHA-256.",
        "pkg_placeholder": "BALIK",
    },
}

_EXT_COPY_PATH = Path(__file__).resolve().parent / "pages_i18n_copy_ext.json"
if _EXT_COPY_PATH.is_file():
    NEW_LANG_COPY.update(json.loads(_EXT_COPY_PATH.read_text(encoding="utf-8")))

LINUX_BSD_SPECS: dict[str, dict[str, object]] = {
    "ubuntu": {
        "title": "Ubuntu",
        "releases": [
            ("https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.7.0", "Ubuntu 24.04.5 · amd64 · DEB 0.7.0"),
            ("https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.7.0", "Ubuntu 24.04.5 · arm64 · DEB 0.7.0"),
            ("https://github.com/tyamada/Folimeld/releases/tag/linux-snap-amd64-v0.7.0", "Ubuntu 24.04.5 · amd64 · strict Snap 0.7.0"),
            ("https://github.com/tyamada/Folimeld/releases/tag/linux-snap-arm64-v0.7.0", "Ubuntu 24.04.5 · arm64 · strict Snap 0.7.0"),
        ],
        "cmd": "sudo apt install ./{pkg}.deb",
        "extra": '<p>Release (strict Snap) → <a href="https://github.com/tyamada/Folimeld/releases/tag/linux-snap-amd64-v0.7.0">amd64</a> · <a href="https://github.com/tyamada/Folimeld/releases/tag/linux-snap-arm64-v0.7.0">arm64</a></p>',
    },
    "debian": {
        "title": "Debian",
        "releases": [
            ("https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.7.0", "Debian 13.7 · amd64 · DEB 0.7.0"),
            ("https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.7.0", "Debian 13.7 · arm64 · DEB 0.7.0"),
        ],
        "cmd": "sudo apt install ./{pkg}.deb",
        "extra": "",
    },
    "kali": {
        "title": "Kali Linux",
        "releases": [
            ("https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.7.0", "Kali Rolling 2026.3 · amd64 · DEB 0.7.0"),
            ("https://github.com/tyamada/Folimeld/releases/tag/kali-arm64-v0.7.0", "Kali 2026.3 · arm64 · DEB 0.7.0"),
        ],
        "cmd": "sudo apt install ./{pkg}.deb",
        "extra": "",
    },
    "opensuse": {
        "title": "openSUSE",
        "releases": [
            ("https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed-amd64-v0.7.0", "openSUSE Tumbleweed 20261110 · amd64 · RPM 0.7.0-1"),
            ("https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed-arm64-v0.7.0", "openSUSE Tumbleweed 20261111 · arm64 · RPM 0.7.0-1"),
            ("https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-amd64-v0.7.0", "openSUSE Leap 16.1 · amd64 · RPM 0.7.0-1"),
            ("https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-arm64-v0.7.0", "openSUSE Leap 16.1 · arm64 · RPM 0.7.0-1"),
        ],
        "cmd": "sudo zypper install ./{pkg}.rpm",
        "extra": "",
    },
    "fedora": {
        "title": "Fedora",
        "releases": [
            ("https://github.com/tyamada/Folimeld/releases/tag/fedora44-amd64-v0.7.0", "Fedora 44 · amd64 · RPM 0.7.0-1"),
            ("https://github.com/tyamada/Folimeld/releases/tag/fedora44-arm64-v0.7.0", "Fedora 44 · arm64 · RPM 0.7.0-1"),
            ("https://github.com/tyamada/Folimeld/releases/tag/fedora45-amd64-v0.7.0", "Fedora 45 · amd64 · RPM 0.7.0-1"),
            ("https://github.com/tyamada/Folimeld/releases/tag/fedora45-arm64-v0.7.0", "Fedora 45 · arm64 · RPM 0.7.0-1"),
        ],
        "cmd": "sudo dnf install ./{pkg}.rpm",
        "extra": "",
    },
    "almalinux": {
        "title": "AlmaLinux",
        "releases": [
            ("https://github.com/tyamada/Folimeld/releases/tag/almalinux9-amd64-v0.7.0", "AlmaLinux 9.8 · amd64 · RPM 0.7.0-1"),
            ("https://github.com/tyamada/Folimeld/releases/tag/almalinux9-arm64-v0.7.0", "AlmaLinux 9.8 · arm64 · RPM 0.7.0-1"),
        ],
        "cmd": "sudo dnf install ./{pkg}.rpm",
        "extra": "",
    },
    "freebsd": {
        "title": "FreeBSD",
        "releases": [
            ("https://github.com/tyamada/Folimeld/releases/tag/freebsd-v0.7.0_1", "FreeBSD 15.1 · amd64 · pkg 0.7.0_1"),
            ("https://github.com/tyamada/Folimeld/releases/tag/freebsd-aarch64-v0.7.0_1", "FreeBSD 15.1 · aarch64 · pkg 0.7.0_1"),
        ],
        "cmd": "sudo pkg add ./{pkg}.pkg",
        "extra": "",
    },
    "netbsd": {
        "title": "NetBSD",
        "releases": [
            ("https://github.com/tyamada/Folimeld/releases/tag/netbsd-v0.7.0", "NetBSD 11.1 · amd64 · tgz 0.7.0"),
            ("https://github.com/tyamada/Folimeld/releases/tag/netbsd-aarch64-v0.7.0", "NetBSD 11.1 · aarch64 · tgz 0.7.0"),
        ],
        "cmd": "/usr/pkg/sbin/pkg_add ./{pkg}.tgz",
        "extra": "",
    },
    "openbsd": {
        "title": "OpenBSD",
        "releases": [
            ("https://github.com/tyamada/Folimeld/releases/tag/openbsd-v0.7.0", "OpenBSD 8.0 · amd64 · tgz · signify 0.7.0"),
            ("https://github.com/tyamada/Folimeld/releases/tag/openbsd-aarch64-v0.7.0", "OpenBSD 8.0 · arm64 · tgz · signify 0.7.0"),
        ],
        "cmd": "signify -V -p folimeld-80-pkg.pub -m SHA256SUMS.txt -x SHA256SUMS.txt.sig",
        "extra": '<p>Release (signify / pkg_add) → <a href="https://github.com/tyamada/Folimeld/releases/tag/openbsd-v0.7.0">amd64</a> · <a href="https://github.com/tyamada/Folimeld/releases/tag/openbsd-aarch64-v0.7.0">arm64</a></p>',
        "openbsd": True,
    },
}


def filename_for(lang: str) -> str:
    return "index.html" if lang == "en" else f"index_{lang}.html"


def section_url(section: str, lang: str) -> str:
    prefix = f"{BASE_URL}/{section}" if section else BASE_URL
    return f"{prefix}/{filename_for(lang)}"


def render_hreflang_block(section: str) -> str:
    lines = [
        f'  <link rel="alternate" hreflang="{lang}" href="{section_url(section, lang)}">'
        for lang, _ in PAGE_LANGUAGES
    ]
    lines.append(f'  <link rel="alternate" hreflang="x-default" href="{section_url(section, "en")}">')
    return "\n".join(lines)


def html_open_tag(lang: str) -> str:
    if lang in RTL_PAGE_LANGUAGES:
        return f'<html lang="{lang}" dir="rtl">'
    return f'<html lang="{lang}">'


def render_nav_links(active_lang: str, aria_label: str = "Language") -> str:
    label_esc = html.escape(aria_label)
    lines = [
        '    <label class="lang-picker">',
        f'      <span class="sr-only">{label_esc}</span>',
        f'      <select aria-label="{label_esc}" onchange="if(this.value)location.href=this.value">',
    ]
    for lang, label in PAGE_LANGUAGES:
        fname = filename_for(lang)
        sel = " selected" if lang == active_lang else ""
        lines.append(f'        <option value="{fname}" lang="{lang}"{sel}>{html.escape(label)}</option>')
    lines.extend([
        "      </select>",
        "    </label>",
    ])
    return "\n".join(lines)


def render_home(lang: str, c: dict[str, str]) -> str:
    fname = filename_for(lang)
    return f"""<!doctype html>
{html_open_tag(lang)}
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(c['home_title'])}</title>
  <meta name="description" content="{html.escape(c['home_desc'])}">
  <link rel="stylesheet" href="assets/site.css">
  <link rel="icon" type="image/png" href="assets/icon.png">
  <link rel="canonical" href="{section_url('', lang)}">
{render_hreflang_block('')}
</head>
<body>
<a class="skip" href="#content">{html.escape(c['skip'])}</a>
<main id="content">
  <nav class="language-switch" aria-label="{html.escape(c['lang_label'])}">
{render_nav_links(lang, c['lang_label'])}
  </nav>
  <header><img class="hero-icon" src="assets/icon.png" alt="" width="128" height="128">
    <h1>Folimeld</h1><p class="lede">{html.escape(c['home_lede'])}</p><p>{html.escape(c['home_desc'])}</p>
  </header>
  <section class="callout"><h2>{html.escape(c['store_heading'])}</h2><p>{html.escape(c['store_body'])}</p>
    <a class="button" href="https://apps.microsoft.com/detail/9P5X2JFZRJC3">Microsoft Store</a>
    <p><a href="https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.12.0">{html.escape(c['store_source'])}</a></p>
    <p><a href="microsoft-store/{fname}">{html.escape(c['store_page_label'])}</a></p>
  </section>
  <section><h2>{html.escape(c['downloads_heading'])}</h2><p>{html.escape(c['downloads_body'])}</p><ul>
<li><a href="windows/{fname}">Windows</a></li>
<li><a href="macos/{fname}">macOS</a></li>
<li><a href="ubuntu/{fname}">Ubuntu</a></li>
<li><a href="debian/{fname}">Debian</a></li>
<li><a href="kali/{fname}">Kali Linux</a></li>
<li><a href="opensuse/{fname}">openSUSE</a></li>
<li><a href="fedora/{fname}">Fedora</a></li>
<li><a href="almalinux/{fname}">AlmaLinux</a></li>
<li><a href="freebsd/{fname}">FreeBSD</a></li>
<li><a href="netbsd/{fname}">NetBSD</a></li>
<li><a href="openbsd/{fname}">OpenBSD</a></li>
  </ul><p><a href="https://github.com/tyamada/Folimeld/releases">GitHub Releases</a></p></section>
  <footer><p><a href="https://tyamada.github.io/manga-prompt-kit/samples/en/">{html.escape(c['samples'])}</a> · <a href="mailto:tyamada.support@gmail.com">{html.escape(c['contact'])}</a></p></footer>
</main>
</body>
</html>
"""


def render_windows(lang: str, c: dict[str, str]) -> str:
    fname = filename_for(lang)
    return f"""<!doctype html>
{html_open_tag(lang)}
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(c['win_lede'])}">
  <title>Folimeld · Windows</title>
  <link rel="stylesheet" href="../assets/site.css">
  <link rel="icon" href="../assets/icon.png" type="image/png">
  <link rel="canonical" href="{section_url('windows', lang)}">
{render_hreflang_block('windows')}
</head>
<body>
<a class="skip" href="#content">{html.escape(c['skip'])}</a>
<main id="content">
  <nav aria-label="{html.escape(c['lang_label'])}">
    <a class="home" href="../{fname}">{html.escape(c['home'])}</a>
{render_nav_links(lang, c['lang_label'])}
  </nav>
  <header>
    <img class="hero-icon" src="../assets/icon.png" alt="" width="128" height="128">
    <h1>Folimeld · Windows</h1>
    <p class="lede">{html.escape(c['win_lede'])}</p>
  </header>
  <section><h2>Microsoft Store</h2>
    <p><a href="../microsoft-store/{fname}">Folimeld 1.0.12.0 · Windows 11 x64 / ARM64</a></p>
  </section>
  <section><h2>{html.escape(c['downloads'])}</h2>
    <ul>
      <li><a href="https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-v0.7.0.0-preview.1">Desktop 0.7.0.0 preview.1 · x64</a></li>
      <li><a href="https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-arm64-v0.7.0.0-preview.1">Desktop 0.7.0.0 preview.1 · ARM64</a></li>
      <li><a href="https://github.com/tyamada/Folimeld/releases/tag/windows-uv-v0.7.0-preview.1">source + uv 0.7.0 preview.1 · x64</a></li>
      <li><a href="https://github.com/tyamada/Folimeld/releases/tag/windows-uv-arm64-v0.7.0-preview.1">source + uv 0.7.0 preview.1 · ARM64</a></li>
      <li><a href="https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-v0.7.0-preview.1">uv tool install 0.7.0 preview.1 · x64</a></li>
      <li><a href="https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-arm64-v0.7.0-preview.1">uv tool install 0.7.0 preview.1 · ARM64</a></li>
    </ul>
  </section>
  <section><h2>{html.escape(c['source_checksums'])}</h2>
    <p><a href="https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.12.0">GitHub Release</a> · <a href="https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.12.0/Folimeld-1.0.12.0-windows-source.zip">Folimeld-1.0.12.0-windows-source.zip</a> · <a href="https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.12.0/source-association.json">source-association.json</a> · <a href="https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.12.0/SHA256SUMS.txt">SHA256SUMS.txt</a></p>
  </section>
  <section><h2>{html.escape(c['guide_en'])}</h2>
    <p><a href="index.html" hreflang="en">{html.escape(c['guide_en'])}</a></p>
  </section>
  <section id="installation-and-limits">
    <h2>{html.escape(c['install_limits'])}</h2>
    <p>{html.escape(c['win_install_intro'])}</p><ul><li>Desktop: <code>setup.exe</code></li><li>source + uv: <code>install_uv.ps1</code> → Folimeld UV</li><li>uv tool install: <code>uv tool install</code> → <code>folimeld</code></li></ul>
    <p>{html.escape(c['limits_note'])}</p>
  </section>
  <footer><p><a href="mailto:tyamada.support@gmail.com">{html.escape(c['contact'])}</a></p></footer>
</main>
</body>
</html>
"""


def render_microsoft_store(lang: str, c: dict[str, str]) -> str:
    fname = filename_for(lang)
    return f"""<!doctype html>
{html_open_tag(lang)}
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(c['ms_lede'])}">
  <title>Folimeld · Microsoft Store</title>
  <link rel="stylesheet" href="../assets/site.css">
  <link rel="icon" href="../assets/icon.png" type="image/png">
  <link rel="canonical" href="{section_url('microsoft-store', lang)}">
{render_hreflang_block('microsoft-store')}
</head>
<body>
<a class="skip" href="#content">{html.escape(c['skip'])}</a>
<main id="content">
  <nav aria-label="{html.escape(c['lang_label'])}">
    <a class="home" href="../{fname}">{html.escape(c['home'])}</a>
{render_nav_links(lang, c['lang_label'])}
  </nav>
  <header>
    <img class="hero-icon" src="../assets/icon.png" alt="" width="128" height="128">
    <h1>Folimeld · Microsoft Store</h1>
    <p class="lede">{html.escape(c['ms_lede'])}</p>
  </header>
  <section><h2>{html.escape(c['downloads'])}</h2>
    <p>Folimeld 1.0.12.0 · Windows 11 x64 / ARM64</p><p><a href="https://apps.microsoft.com/detail/9P5X2JFZRJC3">Microsoft Store</a></p>
  </section>
  <section><h2>{html.escape(c['source_checksums'])}</h2>
    <p><a href="https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.12.0">GitHub Release</a> · <a href="https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.12.0/Folimeld-1.0.12.0-windows-source.zip">Folimeld-1.0.12.0-windows-source.zip</a> · <a href="https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.12.0/source-association.json">source-association.json</a> · <a href="https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.12.0/SHA256SUMS.txt">SHA256SUMS.txt</a></p>
  </section>
  <section><h2>{html.escape(c['guide_en'])}</h2>
    <p><a href="index.html" hreflang="en">{html.escape(c['guide_en'])}</a></p>
  </section>
  <section><h2>{html.escape(c['privacy'])}</h2>
    <p><a href="../privacy/#en" hreflang="en">{html.escape(c['privacy'])} · English</a> · <a href="../privacy/#ja" hreflang="ja">{html.escape(c['privacy'])} · 日本語</a></p>
  </section>
  <section id="installation-and-limits">
    <h2>{html.escape(c['install_limits'])}</h2>
    <ol><li>{html.escape(c['ms_step1'])}</li><li>{html.escape(c['ms_step2'])}</li><li>{html.escape(c['ms_step3'])}</li></ol>
    <p>{html.escape(c['limits_note'])}</p>
  </section>
  <footer><p><a href="mailto:tyamada.support@gmail.com">{html.escape(c['contact'])}</a></p></footer>
</main>
</body>
</html>
"""


def render_macos(lang: str, c: dict[str, str]) -> str:
    fname = filename_for(lang)
    return f"""<!doctype html>
{html_open_tag(lang)}
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(c['macos_lede'])}">
  <title>Folimeld · macOS</title>
  <link rel="stylesheet" href="../assets/site.css">
  <link rel="icon" href="../assets/icon.png" type="image/png">
  <link rel="canonical" href="{section_url('macos', lang)}">
{render_hreflang_block('macos')}
</head>
<body>
<a class="skip" href="#content">{html.escape(c['skip'])}</a>
<main id="content">
  <nav aria-label="{html.escape(c['lang_label'])}">
    <a class="home" href="../{fname}">{html.escape(c['home'])}</a>
{render_nav_links(lang, c['lang_label'])}
  </nav>
  <header>
    <img class="hero-icon" src="../assets/icon.png" alt="" width="128" height="128">
    <h1>Folimeld · macOS</h1>
    <p class="lede">{html.escape(c['macos_lede'])}</p>
  </header>
  <section><h2>{html.escape(c['downloads'])}</h2>
    <p>Folimeld 0.7.0 · Homebrew</p><pre><code>brew install --build-from-source tyamada/tap/folimeld
folimeld</code></pre>
  </section>
  <section><h2>{html.escape(c['source_checksums'])}</h2>
    <p><a href="https://github.com/tyamada/Folimeld/releases/tag/macos-source-v0.7.0">GitHub Release · SHA-256</a></p>
  </section>
  <section><h2>{html.escape(c['guide_en'])}</h2>
    <p><a href="index.html" hreflang="en">{html.escape(c['guide_en'])}</a></p>
  </section>
  <section id="installation-and-limits">
    <h2>{html.escape(c['install_limits'])}</h2>
    <pre><code>brew update
brew upgrade tyamada/tap/folimeld</code></pre>
    <p>{html.escape(c['limits_note'])}</p>
  </section>
  <footer><p><a href="mailto:tyamada.support@gmail.com">{html.escape(c['contact'])}</a></p></footer>
</main>
</body>
</html>
"""


def render_linux_bsd(section: str, lang: str, c: dict[str, str]) -> str:
    spec = LINUX_BSD_SPECS[section]
    title = str(spec["title"])
    fname = filename_for(lang)
    rel_items = "\n".join(
        f'      <li><a href="{url}">{label}</a></li>'
        for url, label in spec["releases"]  # type: ignore[union-attr]
    )
    is_openbsd = bool(spec.get("openbsd"))
    inst_intro = c["openbsd_install_intro"] if is_openbsd else c["pkg_install_intro"]
    cmd = str(spec["cmd"]).format(pkg=c["pkg_placeholder"])
    extra = str(spec["extra"])
    desc = f"Folimeld · {title}. {c['preview_intro']}"
    return f"""<!doctype html>
{html_open_tag(lang)}
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(desc)}">
  <title>Folimeld · {title}</title>
  <link rel="stylesheet" href="../assets/site.css">
  <link rel="icon" href="../assets/icon.png" type="image/png">
  <link rel="canonical" href="{section_url(section, lang)}">
{render_hreflang_block(section)}
</head>
<body>
<a class="skip" href="#content">{html.escape(c['skip'])}</a>
<main id="content">
  <nav aria-label="{html.escape(c['lang_label'])}">
    <a class="home" href="../{fname}">{html.escape(c['home'])}</a>
{render_nav_links(lang, c['lang_label'])}
  </nav>
  <header>
    <img class="hero-icon" src="../assets/icon.png" alt="" width="128" height="128">
    <h1>Folimeld · {title}</h1>
  </header>
  <section id="current-previews">
    <h2>{html.escape(c['previews'])}</h2>
    <p>{html.escape(c['preview_intro'])}</p>
    <ul>
{rel_items}
    </ul>
    <p><a href="index.html" hreflang="en">{html.escape(c['guide_en'])}</a> · <a href="https://github.com/tyamada/Folimeld/releases">GitHub Releases</a></p>
  </section>
  <section id="installation-and-limits">
    <h2>{html.escape(c['install_limits'])}</h2>
    <p>{html.escape(inst_intro)}</p><pre><code>{html.escape(cmd)}</code></pre>{extra}
    <p>{html.escape(c['limits_note'])}</p>
  </section>
  <footer><p><a href="mailto:tyamada.support@gmail.com">{html.escape(c['contact'])}</a></p></footer>
</main>
</body>
</html>
"""


HREFLANG_RE = re.compile(
    r'(?:^[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]+">\r?\n)+',
    re.MULTILINE,
)
NAV_RE = re.compile(r"(<nav\b[^>]*>)(.*?)(</nav>)", re.DOTALL)
HOME_LINK_RE = re.compile(r'^[ \t]*<a class="home"[^>]*>.*?</a>\r?\n?', re.MULTILINE)


def sync_existing_page(path: Path, section: str, lang: str) -> None:
    text = path.read_text(encoding="utf-8")

    # 1. Replace hreflang alternate block
    new_hreflang = render_hreflang_block(section) + "\n"
    text, n_href = HREFLANG_RE.subn(new_hreflang, text, count=1)
    assert n_href == 1, f"Missing hreflang block in {path}"

    # 2. Replace language links inside <nav> with <select> switcher, preserving optional .home link
    def _replace_nav(match: re.Match[str]) -> str:
        open_tag, inner, close_tag = match.groups()
        home_match = HOME_LINK_RE.search(inner)
        home_line = (home_match.group(0).rstrip("\r\n") + "\n") if home_match else ""
        label_match = re.search(r'aria-label="([^"]+)"', open_tag)
        nav_label = html.unescape(label_match.group(1)) if label_match else "Language"
        return f"{open_tag}\n{home_line}{render_nav_links(lang, nav_label)}\n  {close_tag}"

    text, n_nav = NAV_RE.subn(_replace_nav, text, count=1)
    assert n_nav == 1, f"Missing <nav> block in {path}"

    # 3. Update Windows x64 preview links to 0.7.0 on windows pages
    if section == "windows":
        text = text.replace("windows-desktop-v0.6.0.0-preview.1", "windows-desktop-v0.7.0.0-preview.1")
        text = text.replace("Desktop 0.6.0.0 preview.1 · x64", "Desktop 0.7.0.0 preview.1 · x64")
        text = text.replace("x64 Desktop 0.6.0.0 preview.1", "x64 Desktop 0.7.0.0 preview.1")
        text = text.replace("windows-uv-v0.6.0-preview.1", "windows-uv-v0.7.0-preview.1")
        text = text.replace("source + uv 0.6.0 preview.1 · x64", "source + uv 0.7.0 preview.1 · x64")
        text = text.replace("x64 source + uv 0.6.0 preview.1", "x64 source + uv 0.7.0 preview.1")
        text = text.replace("x64 ソース＋uv 0.6.0 preview.1", "x64 ソース＋uv 0.7.0 preview.1")
        text = text.replace("windows-uv-tool-v0.6.0-preview.1", "windows-uv-tool-v0.7.0-preview.1")
        text = text.replace("uv tool install 0.6.0 preview.1 · x64", "uv tool install 0.7.0 preview.1 · x64")
        text = text.replace("x64 uv tool install 0.6.0 preview.1", "x64 uv tool install 0.7.0 preview.1")
        text = text.replace("windows-desktop-arm64-v0.6.0.0-preview.1", "windows-desktop-arm64-v0.7.0.0-preview.1")
        text = text.replace("Desktop 0.6.0.0 preview.1 · ARM64", "Desktop 0.7.0.0 preview.1 · ARM64")
        text = text.replace("windows-uv-arm64-v0.6.0-preview.1", "windows-uv-arm64-v0.7.0-preview.1")
        text = text.replace("source + uv 0.6.0 preview.1 · ARM64", "source + uv 0.7.0 preview.1 · ARM64")
        text = text.replace("windows-uv-tool-arm64-v0.6.0-preview.1", "windows-uv-tool-arm64-v0.7.0-preview.1")
        text = text.replace("uv tool install 0.6.0 preview.1 · ARM64", "uv tool install 0.7.0 preview.1 · ARM64")
        text = text.replace("ARM64 Desktop 0.6.0.0 preview.1", "ARM64 Desktop 0.7.0.0 preview.1")
        text = text.replace("ARM64 source + uv 0.6.0 preview.1", "ARM64 source + uv 0.7.0 preview.1")
        text = text.replace("x64 ソース＋uv 0.4.0 preview.1", "x64 ソース＋uv 0.7.0 preview.1")
        text = text.replace("ARM64 ソース＋uv 0.6.0 preview.1", "ARM64 ソース＋uv 0.7.0 preview.1")
        text = text.replace("ARM64 uv tool install 0.6.0 preview.1", "ARM64 uv tool install 0.7.0 preview.1")

    # 4. Update macOS / Linux / BSD preview links to 0.7.0
    if section == "macos":
        text = text.replace("macos-source-v0.5.0", "macos-source-v0.7.0")
        text = text.replace("macos-source-v0.6.0", "macos-source-v0.7.0")
        text = text.replace("Folimeld 0.5.0 · Homebrew", "Folimeld 0.7.0 · Homebrew")
        text = text.replace("Folimeld 0.6.0 · Homebrew", "Folimeld 0.7.0 · Homebrew")
        text = text.replace("<td>Apple Silicon (arm64)</td><td>0.5.0</td>", "<td>Apple Silicon (arm64)</td><td>0.7.0</td>")
        text = text.replace("<td>Apple Silicon (arm64)</td><td>0.6.0</td>", "<td>Apple Silicon (arm64)</td><td>0.7.0</td>")
    if section in LINUX_BSD_SPECS:
        linux_bsd_replacements = [
            ("linux-deb-amd64-v0.5.0", "linux-deb-amd64-v0.7.0"),
            ("linux-deb-amd64-v0.6.0", "linux-deb-amd64-v0.7.0"),
            ("amd64 · DEB 0.5.0", "amd64 · DEB 0.7.0"),
            ("amd64 · DEB 0.6.0", "amd64 · DEB 0.7.0"),
            ("linux-deb-arm64-v0.5.0", "linux-deb-arm64-v0.7.0"),
            ("linux-deb-arm64-v0.6.0", "linux-deb-arm64-v0.7.0"),
            ("arm64 · DEB 0.5.0", "arm64 · DEB 0.7.0"),
            ("arm64 · DEB 0.6.0", "arm64 · DEB 0.7.0"),
            ("linux-snap-amd64-v0.5.0", "linux-snap-amd64-v0.7.0"),
            ("linux-snap-amd64-v0.6.0", "linux-snap-amd64-v0.7.0"),
            ("amd64 · strict Snap 0.5.0", "amd64 · strict Snap 0.7.0"),
            ("amd64 · strict Snap 0.6.0", "amd64 · strict Snap 0.7.0"),
            ("linux-snap-arm64-v0.5.0", "linux-snap-arm64-v0.7.0"),
            ("linux-snap-arm64-v0.6.0", "linux-snap-arm64-v0.7.0"),
            ("arm64 · strict Snap 0.5.0", "arm64 · strict Snap 0.7.0"),
            ("arm64 · strict Snap 0.6.0", "arm64 · strict Snap 0.7.0"),
            ("kali-arm64-v0.5.0", "kali-arm64-v0.7.0"),
            ("kali-arm64-v0.6.0", "kali-arm64-v0.7.0"),
            ("opensuse-tumbleweed-amd64-v0.5.0", "opensuse-tumbleweed-amd64-v0.7.0"),
            ("opensuse-tumbleweed-amd64-v0.6.0", "opensuse-tumbleweed-amd64-v0.7.0"),
            ("opensuse-tumbleweed-arm64-v0.5.0", "opensuse-tumbleweed-arm64-v0.7.0"),
            ("opensuse-tumbleweed-arm64-v0.6.0", "opensuse-tumbleweed-arm64-v0.7.0"),
            ("opensuse-leap161-amd64-v0.5.0", "opensuse-leap161-amd64-v0.7.0"),
            ("opensuse-leap161-amd64-v0.6.0", "opensuse-leap161-amd64-v0.7.0"),
            ("opensuse-leap161-arm64-v0.5.0", "opensuse-leap161-arm64-v0.7.0"),
            ("opensuse-leap161-arm64-v0.6.0", "opensuse-leap161-arm64-v0.7.0"),
            ("fedora44-amd64-v0.5.0", "fedora44-amd64-v0.7.0"),
            ("fedora44-amd64-v0.6.0", "fedora44-amd64-v0.7.0"),
            ("fedora44-arm64-v0.5.0", "fedora44-arm64-v0.7.0"),
            ("fedora44-arm64-v0.6.0", "fedora44-arm64-v0.7.0"),
            ("fedora45-amd64-v0.5.0", "fedora45-amd64-v0.7.0"),
            ("fedora45-amd64-v0.6.0", "fedora45-amd64-v0.7.0"),
            ("fedora45-arm64-v0.5.0", "fedora45-arm64-v0.7.0"),
            ("fedora45-arm64-v0.6.0", "fedora45-arm64-v0.7.0"),
            ("almalinux9-amd64-v0.5.0", "almalinux9-amd64-v0.7.0"),
            ("almalinux9-amd64-v0.6.0", "almalinux9-amd64-v0.7.0"),
            ("almalinux9-arm64-v0.5.0", "almalinux9-arm64-v0.7.0"),
            ("almalinux9-arm64-v0.6.0", "almalinux9-arm64-v0.7.0"),
            ("amd64 · RPM 0.5.0-1", "amd64 · RPM 0.7.0-1"),
            ("amd64 · RPM 0.6.0-1", "amd64 · RPM 0.7.0-1"),
            ("arm64 · RPM 0.5.0-1", "arm64 · RPM 0.7.0-1"),
            ("arm64 · RPM 0.6.0-1", "arm64 · RPM 0.7.0-1"),
            ("freebsd-v0.5.0_1", "freebsd-v0.7.0_1"),
            ("freebsd-v0.6.0_1", "freebsd-v0.7.0_1"),
            ("amd64 · pkg 0.5.0_1", "amd64 · pkg 0.7.0_1"),
            ("amd64 · pkg 0.6.0_1", "amd64 · pkg 0.7.0_1"),
            ("freebsd-aarch64-v0.5.0_1", "freebsd-aarch64-v0.7.0_1"),
            ("freebsd-aarch64-v0.6.0_1", "freebsd-aarch64-v0.7.0_1"),
            ("aarch64 · pkg 0.5.0_1", "aarch64 · pkg 0.7.0_1"),
            ("aarch64 · pkg 0.6.0_1", "aarch64 · pkg 0.7.0_1"),
            ("netbsd-v0.5.0", "netbsd-v0.7.0"),
            ("netbsd-v0.6.0", "netbsd-v0.7.0"),
            ("amd64 · tgz 0.5.0", "amd64 · tgz 0.7.0"),
            ("amd64 · tgz 0.6.0", "amd64 · tgz 0.7.0"),
            ("netbsd-aarch64-v0.5.0", "netbsd-aarch64-v0.7.0"),
            ("netbsd-aarch64-v0.6.0", "netbsd-aarch64-v0.7.0"),
            ("aarch64 · tgz 0.5.0", "aarch64 · tgz 0.7.0"),
            ("aarch64 · tgz 0.6.0", "aarch64 · tgz 0.7.0"),
            ("openbsd-v0.5.0", "openbsd-v0.7.0"),
            ("openbsd-v0.6.0", "openbsd-v0.7.0"),
            ("amd64 · tgz · signify 0.5.0", "amd64 · tgz · signify 0.7.0"),
            ("amd64 · tgz · signify 0.6.0", "amd64 · tgz · signify 0.7.0"),
            ("openbsd-aarch64-v0.5.0", "openbsd-aarch64-v0.7.0"),
            ("openbsd-aarch64-v0.6.0", "openbsd-aarch64-v0.7.0"),
            ("arm64 · tgz · signify 0.5.0", "arm64 · tgz · signify 0.7.0"),
            ("arm64 · tgz · signify 0.6.0", "arm64 · tgz · signify 0.7.0"),
            ("<td>amd64</td><td>0.5.0</td>", "<td>amd64</td><td>0.7.0</td>"),
            ("<td>amd64</td><td>0.6.0</td>", "<td>amd64</td><td>0.7.0</td>"),
            ("<td>amd64</td><td>0.5.0-1</td>", "<td>amd64</td><td>0.7.0-1</td>"),
            ("<td>amd64</td><td>0.6.0-1</td>", "<td>amd64</td><td>0.7.0-1</td>"),
            ("<td>amd64</td><td>0.5.0_1</td>", "<td>amd64</td><td>0.7.0_1</td>"),
            ("<td>amd64</td><td>0.6.0_1</td>", "<td>amd64</td><td>0.7.0_1</td>"),
            ("<td>arm64</td><td>0.5.0</td>", "<td>arm64</td><td>0.7.0</td>"),
            ("<td>arm64</td><td>0.6.0</td>", "<td>arm64</td><td>0.7.0</td>"),
            ("<td>arm64</td><td>0.5.0-1</td>", "<td>arm64</td><td>0.7.0-1</td>"),
            ("<td>arm64</td><td>0.6.0-1</td>", "<td>arm64</td><td>0.7.0-1</td>"),
            ("<td>aarch64</td><td>0.5.0</td>", "<td>aarch64</td><td>0.7.0</td>"),
            ("<td>aarch64</td><td>0.6.0</td>", "<td>aarch64</td><td>0.7.0</td>"),
            ("<td>aarch64</td><td>0.5.0_1</td>", "<td>aarch64</td><td>0.7.0_1</td>"),
            ("<td>aarch64</td><td>0.6.0_1</td>", "<td>aarch64</td><td>0.7.0_1</td>"),
        ]
        for old, new in linux_bsd_replacements:
            text = text.replace(old, new)

    # 5. Update Microsoft Store 1.0.10.0/1.0.11.0 -> 1.0.12.0, app 0.5.0/0.6.0 -> 0.7.0, and 0.6.0 -> 0.7.0 on home & Ubuntu pages
    if section in ("", "windows", "microsoft-store"):
        text = text.replace("windows-store-v1.0.10.0", "windows-store-v1.0.12.0")
        text = text.replace("windows-store-v1.0.11.0", "windows-store-v1.0.12.0")
        text = text.replace("Folimeld-1.0.10.0-windows-source.zip", "Folimeld-1.0.12.0-windows-source.zip")
        text = text.replace("Folimeld-1.0.11.0-windows-source.zip", "Folimeld-1.0.12.0-windows-source.zip")
        text = text.replace("1.0.10.0", "1.0.12.0").replace("1.0.11.0", "1.0.12.0")
        text = text.replace("app 0.5.0", "app 0.7.0").replace("app 0.6.0", "app 0.7.0")
        text = text.replace("アプリ0.5.0", "アプリ0.7.0").replace("アプリ0.6.0", "アプリ0.7.0")
        text = text.replace("アプリ 0.5.0", "アプリ 0.7.0").replace("アプリ 0.6.0", "アプリ 0.7.0")
    if section == "ubuntu":
        text = text.replace("Version 0.6.0 was checked on Ubuntu 24.04.5", "Version 0.7.0 was checked on Ubuntu 24.04.5")
        text = text.replace("0.6.0はUbuntu 24.04.5", "0.7.0はUbuntu 24.04.5")
    if section == "":
        text = text.replace("Folimeld 0.5.0", "Folimeld 0.7.0").replace("Folimeld 0.6.0", "Folimeld 0.7.0")
        text = text.replace("0.4.0 downloads", "0.7.0 downloads").replace("0.6.0 downloads", "0.7.0 downloads")
        text = text.replace("0.4.0の配布", "0.7.0の配布").replace("0.6.0の配布", "0.7.0の配布")
        text = text.replace("0.4.0のダウンロード", "0.7.0のダウンロード").replace("0.6.0のダウンロード", "0.7.0のダウンロード")
        text = text.replace("0.4.0 ダウンロード", "0.7.0 ダウンロード").replace("0.6.0 ダウンロード", "0.7.0 ダウンロード")
        text = text.replace("0.6.0 的應用程式介面", "0.7.0 的應用程式介面").replace("0.6.0 的介面", "0.7.0 的介面")
        text = text.replace("linux-flatpak-amd64-v0.4.0", "linux-flatpak-amd64-v0.7.0").replace("Linux amd64 Flatpak 0.4.0", "Linux amd64 Flatpak 0.7.0")
        text = text.replace("linux-flatpak-amd64-v0.6.0", "linux-flatpak-amd64-v0.7.0").replace("Linux amd64 Flatpak 0.6.0", "Linux amd64 Flatpak 0.7.0")
        text = text.replace("linux-arch-x86_64-v0.4.0", "linux-arch-x86_64-v0.7.0").replace("Arch Linux x86_64 0.4.0", "Arch Linux x86_64 0.7.0")
        text = text.replace("linux-arch-x86_64-v0.6.0", "linux-arch-x86_64-v0.7.0").replace("Arch Linux x86_64 0.6.0", "Arch Linux x86_64 0.7.0")
        if "linux-flatpak-arm64-v0.7.0" not in text and 'linux-flatpak-amd64-v0.7.0">Linux amd64 Flatpak 0.7.0</a></li>' in text:
            text = text.replace(
                '<li><a href="https://github.com/tyamada/Folimeld/releases/tag/linux-flatpak-amd64-v0.7.0">Linux amd64 Flatpak 0.7.0</a></li>',
                '<li><a href="https://github.com/tyamada/Folimeld/releases/tag/linux-flatpak-amd64-v0.7.0">Linux amd64 Flatpak 0.7.0</a></li><li><a href="https://github.com/tyamada/Folimeld/releases/tag/linux-flatpak-arm64-v0.7.0">Linux arm64 Flatpak 0.7.0</a></li>',
            )
        if "linux-arch-aarch64-v0.7.0" not in text and 'linux-arch-x86_64-v0.7.0">Arch Linux x86_64 0.7.0</a></li>' in text:
            text = text.replace(
                '<li><a href="https://github.com/tyamada/Folimeld/releases/tag/linux-arch-x86_64-v0.7.0">Arch Linux x86_64 0.7.0</a></li>',
                '<li><a href="https://github.com/tyamada/Folimeld/releases/tag/linux-arch-x86_64-v0.7.0">Arch Linux x86_64 0.7.0</a></li><li><a href="https://github.com/tyamada/Folimeld/releases/tag/linux-arch-aarch64-v0.7.0">Arch Linux ARM aarch64 0.7.0</a></li>',
            )
        text = re.sub(r"\b(?:16|31|62)(?=\s*(?:languages|Sprachen|言語|種語言|种语言|개 언어|idiomas|langues|lingue|ngôn ngữ|bahasa|wika|भाषा))", "75", text)
        text = text.replace("62言語", "75言語").replace("62 種語言", "75 種語言").replace("62 种语言", "75 种语言").replace("62개", "75개")
        text = text.replace("62 bahasa", "75 bahasa").replace("62 भाषा", "75 भाषा")
        text = text.replace("0.4.0", "0.7.0").replace("१६", "७५").replace("६२", "७५")

    path.write_text(text, encoding="utf-8", newline="\n")


def main() -> None:
    created = 0
    updated = 0
    for section in SECTIONS:
        sec_dir = DOCS / section if section else DOCS
        for lang, _ in PAGE_LANGUAGES:
            target = sec_dir / filename_for(lang)
            if lang in NEW_LANG_COPY:
                c = NEW_LANG_COPY[lang]
                if section == "":
                    content = render_home(lang, c)
                elif section == "windows":
                    content = render_windows(lang, c)
                elif section == "microsoft-store":
                    content = render_microsoft_store(lang, c)
                elif section == "macos":
                    content = render_macos(lang, c)
                else:
                    content = render_linux_bsd(section, lang, c)
                target.write_text(content, encoding="utf-8", newline="\n")
                created += 1
            else:
                sync_existing_page(target, section, lang)
                updated += 1
    print(f"Synced {updated} existing pages and generated {created} new pages ({updated + created} total across {len(SECTIONS)} sections x {len(PAGE_LANGUAGES)} languages).")


if __name__ == "__main__":
    main()
