# Changelog

[日本語](CHANGELOG_ja.md) | [English](CHANGELOG.md)

## Unreleased

- Updated and published **0.7.0** (75-language UI) packages for macOS Homebrew, all 10 Linux ARM64 targets (DEB, strict Snap, Flatpak, Arch Linux ARM, Kali, openSUSE Leap 16.1, openSUSE Tumbleweed, Fedora 44, Fedora 45, AlmaLinux 9.8), and all 3 ARM64 BSDs (FreeBSD 15.1 aarch64, OpenBSD 8.0 arm64, NetBSD 11.1 aarch64):
  - **macOS Homebrew (`macos-source-v0.7.0`)**: Published `folimeld-0.7.0-source.tar.gz` (SHA-256: `c2ad249a9c6c6cccfbe0f8d8faa4c927ff7333f7b8a6a7d84c4932d7f026bca1`) and updated `tyamada/homebrew-tap` `Formula/folimeld.rb` (`46e0d50`) to 0.7.0; verified `brew install --build-from-source`, `brew test`, `pip check`, all 75 UI locales, and active Sponsors menu ([verification record](documentation/macos-homebrew-070-verification.txt)).
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.7.0`) & strict Snap ARM64 (`linux-snap-arm64-v0.7.0`)**: Built and published `folimeld_0.7.0_arm64.deb` (SHA-256: `8d248c0b31ccbc59174e7fae729f1b3ae400dc9e5eca1aa8a2d6d4ec8e29305f`) and `folimeld_0.7.0_arm64.snap` (SHA-256: `c4fa9a8537a9396e8a29e775f91807966e9c0b7435bd04658f8b527d148129fe`), verifying installation and offscreen launch ([verification record](documentation/linux-arm64-070-verification.txt)).
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.7.0`)**: Built and published `folimeld_0.7.0_arm64.flatpak` (SHA-256: `67796f259d7719283ffb4ad7f714248af82963c8c1b8552e7e8d3ee44ca59c3b`, Freedesktop 25.08 / Python 3.13 / aarch64); verified all 75 UI locales, AES-256 encrypted PDF save/reopen, image-to-PDF conversion, and active Sponsors menu inside the sandbox ([verification record](documentation/linux-flatpak-arm64-070-verification.txt)).
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.7.0`)**: Built and published `folimeld-0.7.0-1-any.pkg.tar.xz` (SHA-256: `b5cca4af589450fbbc1f5e6f363634b39584f40aa820e5d787c5b08ea7434c77`); verified `pacman -U` installation, all 75 UI locales, PySide6 initialization, and active Sponsors menu ([verification record](documentation/linux-arch-aarch64-070-verification.txt)).
  - **Six Linux ARM64 distributions**: Built and verified upgrade installation and offscreen startup on each ARM64 VM for `kali-arm64-v0.7.0`, `opensuse-leap161-arm64-v0.7.0`, `opensuse-tumbleweed-arm64-v0.7.0`, `fedora44-arm64-v0.7.0`, `fedora45-arm64-v0.7.0`, and `almalinux9-arm64-v0.7.0` ([verification record](documentation/linux-arm64-distros-070-verification.txt)).
  - **Three ARM64 BSDs**: Built, published, and verified all 75 UI locales, MuPDF 1.28.2, and active Sponsors menu for `freebsd-aarch64-v0.7.0_1` (`folimeld-0.7.0_1.pkg`, SHA-256: `0154de373bad33ccf820bba3cec2cd6fa74df5d3eabb6fe75edb97df08aebe59`, [verification record](documentation/freebsd-151-aarch64-070-verification.txt)), `openbsd-aarch64-v0.7.0` (Signify-signed `folimeld-0.7.0.tgz`, SHA-256: `b4420ff008dafeae26022e6a85bdf3e6ce12386aedd61a4d52e20d5753f51d73`, [verification record](documentation/openbsd-80-arm64-070-verification.txt)), and `netbsd-aarch64-v0.7.0` (`folimeld-0.7.0.tgz`, SHA-256: `503dd8dca694f2322db17e6fed9c4ce0c26a3034e6a518120abec85623265984`, [verification record](documentation/netbsd-111-aarch64-070-verification.txt)).
  - Synchronized bilingual READMEs (`README_ja.md` / `README.md`) and 75-language GitHub Pages (`docs/`) to 0.7.0.

- **0.7.0 75-language UI localization and 75-language GitHub Pages (975 pages)** (achieving full union parity with Android Utility `1.2.24` 72 languages and Android Viewer `2.1.64` 74 languages):
  - **Expanded UI localization from 62 to 75 languages** (`locales/*.json`, `folimeld/i18n.py`): added 13 languages (191 keys and standard dialog button labels each) — 4 Southeast/South Asian (`my` Burmese, `km` Khmer, `lo` Lao, `si` Sinhala), 4 Caucasus/Central/East Asian (`hy` Armenian, `mn` Mongolian, `uz` Uzbek, `ky` Kyrgyz), and 5 European (`eu` Basque, `gl` Galician, `be` Belarusian, `ru` Russian, `rm` Romansh).
  - **Expanded GitHub Pages (`docs/`) to 75 languages / 975 pages** (`tools/sync_pages_i18n.py`, `tools/pages_i18n_copy_ext.json`, `tests/test_pages_i18n.py`): generated and synchronized all 13 sections × 75 languages (975 HTML pages) with 75-language + `x-default` `hreflang` alternates and the `<select>` language switcher.
  - **Updated i18n quality gates** (`tests/test_i18n.py`, `tests/test_v040_features.py`): automated CI checks covering key parity, format placeholder parity, English-residue audit, and searchable language selection across all 75 locales.

- Updated and published **0.6.0** (62-language UI with RTL layout and searchable language dialog) packages for macOS Homebrew, all 10 Linux ARM64 targets (DEB, strict Snap, Flatpak, Arch Linux ARM, Kali, openSUSE Leap 16.1, openSUSE Tumbleweed, Fedora 44, Fedora 45, AlmaLinux 9.8), and all 3 ARM64 BSDs (FreeBSD 15.1 aarch64, OpenBSD 8.0 arm64, NetBSD 11.1 aarch64):
  - **macOS Homebrew (`macos-source-v0.6.0`)**: Published `folimeld-0.6.0-source.tar.gz` (SHA-256: `2bae70fa4a08195a3f1996a46a9f76df830c71153b000098785d936fab02769a`) and updated `tyamada/homebrew-tap` `Formula/folimeld.rb` (`d832ce3`) to 0.6.0; verified `brew install --build-from-source`, `brew test`, `pip check`, all 62 UI locales, and active Sponsors menu ([verification record](documentation/macos-homebrew-060-verification.txt)).
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.6.0`) & strict Snap ARM64 (`linux-snap-arm64-v0.6.0`)**: Built and published `folimeld_0.6.0_arm64.deb` (SHA-256: `083db1275d67ec15ab2e0f5a24571b06a26bf00c76ef3f73454829c1dc6a1cd6`) and `folimeld_0.6.0_arm64.snap` (SHA-256: `1eb48d87af1ac647b2172177238e90b983ad753d7f2f12df53f374328da2a7cb`), verifying installation and offscreen launch ([verification record](documentation/linux-arm64-060-verification.txt)).
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.6.0`)**: Built and published `folimeld_0.6.0_arm64.flatpak` (SHA-256: `7b6acc9c9eadf7f599159ba03c392a2b1ca7bacc5bea87562a66883e4e586817`, Freedesktop 25.08 / Python 3.13 / aarch64); verified all 62 UI locales, AES-256 encrypted PDF save/reopen, image-to-PDF conversion, and active Sponsors menu inside the sandbox ([verification record](documentation/linux-flatpak-arm64-060-verification.txt)).
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.6.0`)**: Built and published `folimeld-0.6.0-1-any.pkg.tar.xz` (SHA-256: `76a32804eba15fd78f5aff0b0e67726c4dec09ba418453629377ba270e707088`); verified `pacman -U` installation, all 62 UI locales, PySide6 initialization, and active Sponsors menu ([verification record](documentation/linux-arch-aarch64-060-verification.txt)).
  - **Six Linux ARM64 distributions**: Built and verified upgrade installation and offscreen startup on each ARM64 VM for `kali-arm64-v0.6.0`, `opensuse-leap161-arm64-v0.6.0`, `opensuse-tumbleweed-arm64-v0.6.0`, `fedora44-arm64-v0.6.0`, `fedora45-arm64-v0.6.0`, and `almalinux9-arm64-v0.6.0` ([verification record](documentation/linux-arm64-distros-060-verification.txt)).
  - **Three ARM64 BSDs**: Built, published, and verified all 62 UI locales, MuPDF 1.28.2, and active Sponsors menu for `freebsd-aarch64-v0.6.0_1` (`folimeld-0.6.0_1.pkg`, SHA-256: `b270299719e9a13fbeadcd5702fd68a24ae940a85aee3c719796bb860c6f9b8c`, [verification record](documentation/freebsd-151-aarch64-060-verification.txt)), `openbsd-aarch64-v0.6.0` (Signify-signed `folimeld-0.6.0.tgz`, SHA-256: `210faedaf35d7c7e3c3cd1ca4ef02917980ca3324d57730b8b6ff5c5a4f4cd69`, [verification record](documentation/openbsd-80-arm64-060-verification.txt)), and `netbsd-aarch64-v0.6.0` (`folimeld-0.6.0.tgz`, SHA-256: `0a0b4ba732e415f4cfea1eb3546744e4f5f7163a5c5e95a7c5e659d29a08fc25`, [verification record](documentation/netbsd-111-aarch64-060-verification.txt)).
  - Synchronized bilingual READMEs (`README_ja.md` / `README.md`) and 62-language GitHub Pages (`docs/`) to 0.6.0.

- **0.6.0 62-language UI localization, RTL layout support, and searchable language selector dialog** (achieving full language parity with Android Utility `1.2.23` 61 languages plus European Portuguese `pt-PT` from Android Viewer `2.1.47`):
  - **Expanded UI localization from 31 to 62 languages** (`locales/*.json`, `folimeld/i18n.py`): added 31 languages (191 keys and standard dialog button labels each) — 12 European LTR (`hr`, `bg`, `sl`, `lt`, `lv`, `et`, `is`, `sr`, `mk`, `sq`, `ca`, `pt_PT`), 8 South Asian LTR (`bn`, `ta`, `mr`, `te`, `gu`, `kn`, `ml`, `pa`), 7 Caucasus/Central Asian/African LTR (`ka`, `kk`, `az`, `sw`, `af`, `zu`, `am`), and 4 RTL (`ar`, `he`, `fa`, `ur`) — plus locale normalization for `iw` → `he` and `pt-PT` / `pt_PT` → `pt_PT`.
  - **Automatic RTL layout direction** (`folimeld/i18n.py`, `folimeld/app.py`): automatically applies `QApplication.setLayoutDirection(Qt.LayoutDirection.RightToLeft)` on startup when running in Arabic (`ar`), Hebrew (`he`), Persian (`fa`), or Urdu (`ur`).
  - **Searchable language selector dialog** (`folimeld/language_dialog.py`, `folimeld/app.py`): replaced the flat `Settings → Language` submenu with a searchable dialog filtering by native language name, English name, or BCP 47/locale code (including hyphenated forms such as `pt-pt`).
  - **Strengthened i18n quality gates** (`tests/test_i18n.py`, `tests/test_v040_features.py`): automated CI checks covering key parity, format placeholder parity, English-residue audit, RTL layout direction, and `LanguageDialog` search/selection across all 62 locales.
  - **Expanded GitHub Pages (`docs/`) to 62 languages / 806 pages** (`tools/sync_pages_i18n.py`, `tools/pages_i18n_copy_ext.json`, `docs/assets/site.css`, `tests/test_pages_i18n.py`): generated and synchronized all 13 sections × 62 languages (806 HTML pages), replaced the flat `<nav>` link bar with an accessible `<select>` language switcher, and added `dir="rtl"` plus RTL logical CSS support for Arabic, Hebrew, Persian, and Urdu.

- Updated and published **0.5.0** (31-language UI) packages for macOS Homebrew, all 10 Linux ARM64 targets (DEB, strict Snap, Flatpak, Arch Linux ARM, Kali, openSUSE Leap 16.1, openSUSE Tumbleweed, Fedora 44, Fedora 45, AlmaLinux 9.8), and all 3 ARM64 BSDs (FreeBSD 15.1 aarch64, OpenBSD 8.0 arm64, NetBSD 11.1 aarch64):
  - **macOS Homebrew (`macos-source-v0.5.0`)**: Published `folimeld-0.5.0-source.tar.gz` (SHA-256: `010e5da695b5f13dcfc56c3c5887cfa74a95ed8feddf85767c5adb1e701e7860`) and updated `tyamada/homebrew-tap` `Formula/folimeld.rb` (`0cfd67b`) to 0.5.0; verified `brew install --build-from-source`, `brew test`, `pip check`, all 31 UI locales, and active Sponsors menu ([verification record](documentation/macos-homebrew-050-verification.txt)).
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.5.0`) & strict Snap ARM64 (`linux-snap-arm64-v0.5.0`)**: Built and published `folimeld_0.5.0_arm64.deb` (SHA-256: `d69a4ba38eb27e297d1cd78cb9c7b6296088186e78597f1683a747f5066b574f`) and `folimeld_0.5.0_arm64.snap` (SHA-256: `98a226b3c2ffd9355143fb73113cc1656ec5ab8f75c60437472ec2b1df78d052`), verifying installation and offscreen launch ([verification record](documentation/linux-arm64-050-verification.txt)).
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.5.0`)**: Built and published `folimeld_0.5.0_arm64.flatpak` (SHA-256: `ba0b009ccd0998a7e5da2a12a1211f13e991d4a343cbc08aa6fb5dc5a8a7958a`, Freedesktop 25.08 / Python 3.13 / aarch64); verified all 31 UI locales, AES-256 encrypted PDF save/reopen, image-to-PDF conversion, and active Sponsors menu inside the sandbox ([verification record](documentation/linux-flatpak-arm64-050-verification.txt)).
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.5.0`)**: Built and published `folimeld-0.5.0-1-any.pkg.tar.xz` (SHA-256: `9d9d320452dba9f1273bbb16f9e3807586d57f331ba91111d2f007aecf5726f5`); verified `pacman -U` installation, all 31 UI locales, PySide6 initialization, and active Sponsors menu ([verification record](documentation/linux-arch-aarch64-050-verification.txt)).
  - **Six Linux ARM64 distributions**: Built and verified upgrade installation and offscreen startup on each ARM64 VM for `kali-arm64-v0.5.0`, `opensuse-leap161-arm64-v0.5.0`, `opensuse-tumbleweed-arm64-v0.5.0`, `fedora44-arm64-v0.5.0`, `fedora45-arm64-v0.5.0`, and `almalinux9-arm64-v0.5.0` ([verification record](documentation/linux-arm64-distros-050-verification.txt)).
  - **Three ARM64 BSDs**: Built, published, and verified all 31 UI locales, MuPDF 1.28.2, and active Sponsors menu for `freebsd-aarch64-v0.5.0_1` (`folimeld-0.5.0_1.pkg`, SHA-256: `6fbbc716ec980b461be6d034377efa71a50551d2c62e2b9a0d9cb79fa950f03b`, [verification record](documentation/freebsd-151-aarch64-050-verification.txt)), `openbsd-aarch64-v0.5.0` (Signify-signed `folimeld-0.5.0.tgz`, SHA-256: `493a83fa66d9ae4e8cbdb97a7d1c4346d198a5362c6d70cf771c05b29c8327f2`, [verification record](documentation/openbsd-80-arm64-050-verification.txt)), and `netbsd-aarch64-v0.5.0` (`folimeld-0.5.0.tgz`, SHA-256: `096e0bbf07d3c76a59d1aa7b95290f512e7b55c90413b574d4b49e475cdbcc49`, [verification record](documentation/netbsd-111-aarch64-050-verification.txt)).
  - Synchronized bilingual READMEs (`README_ja.md` / `README.md`) and 31-language GitHub Pages (`docs/`) to 0.5.0.

- **0.5.0 31-language UI localization and i18n quality gates** (reaching full language parity with Android Utility `v1.2.20` and Android Viewer `v2.1.27`):
  - **Expanded UI localization from 16 to 31 languages** (`locales/*.json`, `folimeld/i18n.py`): added 15 languages (190 keys and standard dialog button labels each) — Thai (`th`), Hindi (`hi`), Polish (`pl`), Dutch (`nl`), Swedish (`sv`), Czech (`cs`), Hungarian (`hu`), Romanian (`ro`), Greek (`el`), Danish (`da`), Norwegian Bokmål (`nb`), Finnish (`fi`), Turkish (`tr`), Ukrainian (`uk`), and Slovak (`sk`) — plus locale normalization aliases `no` / `nn` → `nb`.
  - **Added English-residue audit and 31-language verification tests** (`tests/test_i18n.py`, `tests/test_v040_features.py`): automated CI checks verifying key parity, placeholder parity, `I18n.load()` across all 31 locales, and zero unexpected untranslated English residue across all 30 non-English locales.

- Updated and published **0.4.0** packages for six additional Linux ARM64 distributions (Kali, openSUSE Leap 16.1, openSUSE Tumbleweed, Fedora 44, Fedora 45, AlmaLinux 9.8) and ARM64 BSDs (FreeBSD 15.1 aarch64, OpenBSD 8.0 arm64, NetBSD 11.1 aarch64):
  - **Six Linux ARM64 distributions**: Built and verified upgrade installation and offscreen startup on each ARM64 VM for `kali-arm64-v0.4.0` (`folimeld_0.4.0_arm64.deb`), `opensuse-leap161-arm64-v0.4.0` (`folimeld-0.4.0-1.lp161.aarch64.rpm`), `opensuse-tumbleweed-arm64-v0.4.0` (`folimeld-0.4.0-1.tw20261111.aarch64.rpm`), `fedora44-arm64-v0.4.0` (`folimeld-0.4.0-1.fc44.aarch64.rpm`), `fedora45-arm64-v0.4.0` (`folimeld-0.4.0-1.fc45.aarch64.rpm`), and `almalinux9-arm64-v0.4.0` (`folimeld-0.4.0-1.alma9_8.aarch64.rpm`) ([verification record](documentation/linux-arm64-distros-040-verification.txt)).
  - **FreeBSD 15.1 aarch64 (`freebsd-aarch64-v0.4.0_1`)**: Built and published `folimeld-0.4.0_1.pkg` (SHA-256: `8a786fcdb7170078f7a58d68044c59838434f7309c5b5b8e1a6bd658132122ff`); verified `pkg add -f`, all 16 UI locales, PyMuPDF 1.28.2, and active Sponsors menu ([verification record](documentation/freebsd-151-aarch64-040-verification.txt)).
  - **OpenBSD 8.0 arm64 (`openbsd-aarch64-v0.4.0`)**: Built, Signify-signed, and published `folimeld-0.4.0.tgz` (SHA-256: `e554eadb7190f78a9e3705841b12e82dbe946d6e12b9107116af03a95768f815`) and `folimeld-mupdf-1.28.2.tgz`; verified signature-checked `pkg_add`, all 16 UI locales, and active Sponsors menu ([verification record](documentation/openbsd-80-arm64-040-verification.txt)).
  - **NetBSD 11.1 aarch64 (`netbsd-aarch64-v0.4.0`)**: Built and published `folimeld-0.4.0.tgz` (SHA-256: `d6d0367260685e9faaebabdc9d2c33c6b7ca1b8602b2a62a04babbc2e6cbf0f1`); verified `/usr/pkg/sbin/pkg_add -u`, all 16 UI locales, and active Sponsors menu ([verification record](documentation/netbsd-111-aarch64-040-verification.txt)).
  - Synchronized bilingual READMEs (`README_ja.md` / `README.md`) and GitHub Pages (`docs/`) to 0.4.0.

- Updated and published **0.4.0** Linux ARM64 packages (Ubuntu/Debian DEB, strict Snap, Flatpak, Arch Linux ARM):
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.4.0`)**: Built and published `folimeld_0.4.0_arm64.deb` (SHA-256: `4e77cfc05abc969af9791ff00daeee12d73802580399c83b4838a56ef585adf8`) on an Ubuntu 24.04 ARM64 VM; verified `dpkg -i` installation and offscreen startup ([verification record](documentation/linux-arm64-040-verification.txt)).
  - **Ubuntu 24.04.5 strict Snap ARM64 (`linux-snap-arm64-v0.4.0`)**: Built and published `folimeld_0.4.0_arm64.snap` (SHA-256: `ce9046085e19d5fbd3c2b4d0bb21a3b6231ab9ebf30d6151997b6c2be24d7041`, core24 strict confinement with `network` plug) and verified offscreen binary launch ([verification record](documentation/linux-arm64-040-verification.txt)).
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.4.0`)**: Built and published `folimeld_0.4.0_arm64.flatpak` (SHA-256: `42ab25f15887dcbc2df90272a6cce29ae8f74db3d5cccec12cd15b7d50210644`) on Freedesktop 25.08 / Python 3.13 / aarch64; verified all 16 UI locales, 8-page PDF rotation, AES-256 password-encrypted save/reopen, image-to-PDF conversion, and active Sponsors menu inside the Flatpak sandbox ([verification record](documentation/linux-flatpak-arm64-040-verification.txt)).
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.4.0`)**: Built and published `folimeld-0.4.0-1-any.pkg.tar.xz` (SHA-256: `4f9b8aea957fcc7770840846fa474625447ac52ce3cd1988e82e03824d3eb837`) on Arch Linux ARM aarch64 (Python 3.14.10 / PyMuPDF 2.2); verified `pacman -U` installation, all 16 UI locales, PDF processing, and active Sponsors menu ([verification record](documentation/linux-arch-aarch64-040-verification.txt)).
  - Synchronized bilingual READMEs (`README_ja.md` / `README.md`) and GitHub Pages (`docs/ubuntu/`, `docs/debian/`) to 0.4.0.

- Updated and published the **0.4.0** macOS Homebrew package:
  - **macOS Homebrew (`macos-source-v0.4.0`)**: Published `folimeld-0.4.0-source.tar.gz` (SHA-256: `abeab87b77ae1c1484d663f3631a196b121d2fab06a5058be417aa8dd91c1def`) and updated `Formula/folimeld.rb` in `tyamada/homebrew-tap` (`5e876ed`) to 0.4.0. Verified `brew install --build-from-source`, `brew test`, `pip check`, all 16 UI locales, and active Sponsors menu with the `homebrew` distribution label ([verification record](documentation/macos-homebrew-040-verification.txt)). Synchronized bilingual READMEs and GitHub Pages (`docs/macos/`).

- **0.4.0 feature improvements and 16-language localization** (aligned with iOS Utility and Android Utility):
  - **New PDF page editing tools** (`folimeld/model.py`, `folimeld/dialogs.py`, `folimeld/app.py`): smart page split (vertical left/right with optional RTL order, and horizontal top/bottom), uniform margin trim (clamped 1%–40% with minimum-size boundary protection), duplicate selected pages (`Ctrl+D`), invert selection (`Ctrl+Shift+A`), export selected pages to a new PDF (`Ctrl+Shift+E`), and duplicate `.pdf` extension prevention on save. All editing actions support Undo/Redo.
  - **Zoomable page preview** (`folimeld/preview_dialog.py`): launch via thumbnail double-click, `Space`, or the Edit menu; supports 1x–5x zoom, drag panning, page navigation, and RTL reading order.
  - **Help, diagnostics, and sample catalogue improvements**: added official Japanese and English YouTube video guide links to `folimeld/help_dialog.py`; added a local diagnostics log viewer and copy dialog (`folimeld/diagnostics.py`, `DiagnosticsDialog`, never auto-transmitted); persisted the sample dialog's episode sort order (`latest` / `first`).
  - **Expanded UI localization from 9 to 16 languages** (`locales/*.json`, `folimeld/i18n.py`): added Italian (`it`), Vietnamese (`vi`), Indonesian (`id`), Filipino (`fil`), Nepali (`ne`), Traditional Chinese Hong Kong (`zh_HK`), and Malay (`ms`), with automatic locale normalization for `tl` → `fil`, `in` → `id`, and `zh-HK` → `zh_HK`.

- Updated and published **0.3.11** packages for macOS Homebrew, Linux ARM64 (DEB, Flatpak, Arch Linux ARM), and ARM64 BSDs (FreeBSD 15.1 aarch64, OpenBSD 8.0 arm64, NetBSD 11.1 aarch64):
  - **macOS Homebrew (`macos-source-v0.3.11`)**: Published `folimeld-0.3.11-source.tar.gz` (SHA-256: `82758338b774f596a1bd66cd2809a6e4854cc97ff99985ed9416d4a8a4e8deea`) and updated `Formula/folimeld.rb` in `tyamada/homebrew-tap` (`bb311c2`) to 0.3.11. Verified `brew install --build-from-source`, `brew test`, `pip check`, and active Sponsors menu with the `homebrew` distribution label ([verification record](documentation/macos-homebrew-0311-verification.txt)).
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.3.11`)**: Built and published `folimeld_0.3.11_arm64.deb` (SHA-256: `593faac1dc68c112d841ac75882c0e6ae15094496b1799eeebd962eeba2efd09`) on an Ubuntu 24.04 ARM64 VM; verified `dpkg -i` installation and offscreen startup ([verification record](documentation/linux-arm64-0311-verification.txt)).
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.3.11`)**: Built and published `folimeld_0.3.11_arm64.flatpak` (SHA-256: `460eaa74af841fe40fe07c6df931beb623cf81bbefd808c47d38598a675985ed`) on Freedesktop 25.08 / Python 3.13 / aarch64; verified all 9 locales, 8-page PDF rotation, AES-256 password-encrypted save/reopen, image-to-PDF conversion, and active Sponsors menu inside the Flatpak sandbox ([verification record](documentation/linux-flatpak-arm64-0311-verification.txt)).
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.3.11`)**: Built and published `folimeld-0.3.11-1-any.pkg.tar.xz` (SHA-256: `0ac75c4438890517f96ae2508a18c9f4157b9a093d6af06dc0d1cd42928f95c3`) on Arch Linux ARM aarch64 (Python 3.14.10 / PyMuPDF 2.1); verified `pacman -U` installation, all 9 locales, PDF processing, and active Sponsors menu ([verification record](documentation/linux-arch-aarch64-0311-verification.txt)).
  - **FreeBSD 15.1 aarch64 (`freebsd-aarch64-v0.3.11_1`)**: Built and published `folimeld-0.3.11_1.pkg` (SHA-256: `d73e3da86d8d9f15b195bc41a013651cfbc4fc8fbe9fcaaee210595b57d2732b`); verified `pkg add -f`, offscreen GUI launch, PyMuPDF 1.28.2, and active Sponsors menu ([verification record](documentation/freebsd-151-aarch64-0311-verification.txt)).
  - **OpenBSD 8.0 arm64 (`openbsd-aarch64-v0.3.11`)**: Built, Signify-signed, and published `folimeld-0.3.11.tgz` (SHA-256: `65029e2981f8a8bae9874bd5b0f7e713e1af7ca7d8bdae0b2afbeb1ecd10402c`) and `folimeld-mupdf-1.28.2.tgz`; verified signature-checked `pkg_add`, offscreen GUI launch, and active Sponsors menu ([verification record](documentation/openbsd-80-arm64-0311-verification.txt)).
  - **NetBSD 11.1 aarch64 (`netbsd-aarch64-v0.3.11`)**: Built and published `folimeld-0.3.11.tgz` (SHA-256: `918495b876a5f270ad52092456c336ad4da205c094d65000c24949c7489b4469`); verified `/usr/pkg/sbin/pkg_add -u`, offscreen GUI launch, and active Sponsors menu ([verification record](documentation/netbsd-111-aarch64-0311-verification.txt)).
  - Synchronized version numbers and release links across bilingual READMEs (`README_ja.md` / `README.md`) and GitHub Pages (`docs/`).

- Published Linux ARM64 trial releases for Flatpak and Arch Linux ARM 0.3.10:
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.3.10`)**: Built and installed `folimeld_0.3.10_arm64.flatpak` (SHA-256: `052eb92a18e1274aac32c770a7f74474271e3936cc69f3e075282bedef8a0cf9`) on an Ubuntu 24.04 ARM64 VM (Freedesktop 25.08 / Python 3.13 / aarch64). Verified launch, all 9 locales, 8-page PDF rotation, AES-256 password-encrypted save/reopen, image-to-PDF conversion, and active Sponsors menu inside the Flatpak sandbox ([verification record](documentation/linux-flatpak-arm64-0310-verification.txt)).
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.3.10`)**: Built and installed `folimeld-0.3.10-1-any.pkg.tar.xz` (SHA-256: `6db1ca127c4034e931d154b92144f185dc3f4634676fbafaa5c9ffc0e6907e66`) in an Arch Linux ARM aarch64 environment (Python 3.14.10 / PyMuPDF 2.1) via `pacman -U`. Verified all 9 locales, 8-page PDF rotation, AES-256 password-encrypted save/reopen, image-to-PDF conversion, and active Sponsors menu ([verification record](documentation/linux-arch-aarch64-0310-verification.txt)).
  - Added both trial releases to the bilingual README download tables (`README_ja.md` / `README.md`).

- Expanded East Asia localization for South Korea, Taiwan, Hong Kong, and Macao: added Traditional Chinese locale (`locales/zh_TW.json` / `繁體中文`) with automatic OS/Qt locale routing for `zh_TW`, `zh_HK`, `zh_MO`, and `zh_Hant` in `folimeld/i18n.py`, completed all 37 missing password and sample-PDF keys in `locales/ko.json` and `locales/zh.json` aligned with `MihirakiPDFUtility_Android` / `MihirakiPDFViewer_Android` terminology, added unit tests (`tests/test_i18n.py`), and added Korean (`#ko`) and Traditional Chinese (`#zh-Hant`) sections to `docs/privacy/index.html`.

- Added a Microsoft Store (MSIX)-only update check (`folimeld/store_update.py`): checks Windows' built-in `StoreContext.get_app_and_optional_store_package_updates_async()` on startup, displays an "Update" button in the status bar only when a newer Store package is available, and opens Folimeld's Microsoft Store product page (`ms-windows-store://pdp/?ProductId=9P5X2JFZRJC3`) when clicked; synchronized all 8 locales, added unit tests (`tests/test_store_update.py`), and updated the privacy policy (`docs/privacy/index.html`).

- Extended the Microsoft Store (MSIX)-only one-time in-app purchase "Folimeld Supporter Badge" to three Durable tiers (Bronze `folimeld.supporter.bronze` \$1.99 / ¥200, Silver `folimeld.supporter.silver` \$4.99 / ¥500, Gold `folimeld.supporter.gold` \$9.99 / ¥1,000), displaying tier-styled permanent status bar badges, About dialog badges, and Help menu items for the highest owned tier; synchronized all 8 locales (`locales/*.json`), unit tests (`tests/test_store_support.py`), and bilingual specifications (`documentation/windows-store-purchases_ja.md`, `windows-store-purchases.md`).

- Updated and published 0.3.7 packages for macOS Homebrew, ARM64 BSDs (FreeBSD 15.1 aarch64, NetBSD 11.1 aarch64, OpenBSD 8.0 arm64), and Ubuntu / Debian ARM64 (DEB and strict Snap):
  - **macOS Homebrew (`macos-source-v0.3.7`)**: Published `folimeld-0.3.7-source.tar.gz` and updated `Formula/folimeld.rb` in `tyamada/homebrew-tap` to 0.3.7. Verified `brew install --build-from-source`, `brew test`, `pip check`, and active Sponsors menu with `distribution="homebrew"` ([verification record](documentation/macos-homebrew-037-verification.txt)).
  - **FreeBSD 15.1 aarch64 (`freebsd-aarch64-v0.3.7_1`)**: Built and published `folimeld-0.3.7_1.pkg`; verified `pkg add -f`, offscreen GUI launch, PyMuPDF 1.28.2, and active Sponsors menu ([verification record](documentation/freebsd-151-aarch64-037-verification.txt)).
  - **OpenBSD 8.0 arm64 (`openbsd-aarch64-v0.3.7`)**: Built, Signify-signed, and published `folimeld-0.3.7.tgz` and `folimeld-mupdf-1.28.2.tgz`; verified signature-checked `pkg_add`, offscreen GUI launch, and active Sponsors menu ([verification record](documentation/openbsd-80-arm64-037-verification.txt)).
  - **NetBSD 11.1 aarch64 (`netbsd-aarch64-v0.3.7`)**: Built and published `folimeld-0.3.7.tgz`; verified `/usr/pkg/sbin/pkg_add -u`, offscreen GUI launch, and active Sponsors menu ([verification record](documentation/netbsd-111-aarch64-037-verification.txt)).
  - **Ubuntu / Debian ARM64 (`linux-deb-arm64-v0.3.7` / `linux-snap-arm64-v0.3.7`)**: Built and published `folimeld_0.3.7_arm64.deb` and `folimeld_0.3.7_arm64.snap` on an Ubuntu 24.04 ARM64 VM; verified DEB installation and offscreen startup ([verification record](documentation/linux-arm64-037-verification.txt)).
  - Synchronized version numbers and release links across bilingual READMEs (`README_ja.md` / `README.md`) and GitHub Pages (`docs/`).

- Published three Windows 11 ARM64 (Copilot+ PC / Snapdragon X Elite) preview packages for Folimeld 0.3.7 (Desktop 0.3.7.0) to GitHub Releases:
  - **Source + uv preview (0.3.7)**: `windows-uv-arm64-v0.3.7-preview.1` (`Folimeld-0.3.7-windows-arm64-uv-source-bc5c14d-candidate1.zip`, SHA-256: `59CEA1C9B1BAD141B706EDBC4333558DD52DDBEB658D15D1A19DEE00C5CE5CC3`). Automatically retrieves and validates PSF-signed CPython 3.12.10 ARM64 and uv 0.13.8 aarch64, operating safely under Smart App Control (SAC).
  - **uv tool install preview (0.3.7)**: `windows-uv-tool-arm64-v0.3.7-preview.1` (Pure Python Wheel `folimeld-0.3.7-py3-none-any.whl`, SHA-256: `6404BD488860565051D6D8596934EDBAC8C07B746845D05E29C16D41D912726B`). Installs and runs in an isolated `uv tool` CPython 3.12.x environment with 14 pinned dependencies (`requirements-windows-arm64-uv.lock`).
  - **Desktop installer preview (0.3.7.0)**: `windows-desktop-arm64-v0.3.7.0-preview.1` (`Folimeld-Desktop-0.3.7.0-arm64-setup.exe`, ~37.8 MB, SHA-256: `EA58DB0103BBCF94E9118B45914F3E6292EEA03E08FAFC254DDDFA258DFCCC36`). ARM64 native (PE Machine `0xAA64`, ARM64 CRT 14.52.37029.0) per-user installer requiring no pre-installed Python or uv.
  - Synchronized bilingual READMEs, download guides, GitHub Pages (`docs/windows/`), internal manifests, SHA-256 checksums, and source association ledgers.

- For the upcoming Microsoft Store release (Submission 3 / package version 1.0.4.0, app version 0.3.7), built native Store MSIX packages on x64 and ARM64 hardware (`Folimeld_1.0.4.0_x64.msix`, `Folimeld_1.0.4.0_arm64.msix`), passed static checks (`msix_preflight`), completed source bundle association, recorded both candidate package hashes in the release plan (`windows-store-release-plan.md`) and acceptance checklist (`windows-store-acceptance.md`), updated bilingual screenshots and the privacy policy (`docs/privacy/index.html`), and submitted Submission 3 to Partner Center for Certification review on 2026-11-22.

- Publish 0.3.5 amd64 packages for FreeBSD 15.1, NetBSD 11.1, and OpenBSD 8.0: Published preview Releases for `folimeld-0.3.5_1.pkg` (FreeBSD 15.1 amd64), `folimeld-0.3.5.tgz` (NetBSD 11.1 amd64), and `folimeld-0.3.5.tgz` with `folimeld-mupdf-1.28.2.tgz` (OpenBSD 8.0 amd64, signed with Signify). Synchronized English and Japanese installation guides (`documentation/freebsd-install*.md`, `netbsd-install*.md`, `openbsd-install*.md`) and README download tables.

- Publish Ubuntu amd64 strict Snap 0.3.5 package: Built core24-based `folimeld_0.3.5_amd64.snap` (SHA-256: `ff71a176dba771542998b5bf48f7d89e9d118f34c937c620de897af0e4dc4570`) on Ubuntu 24.04.5 LTS amd64, verifying `snap install --dangerous` update installation, active interface plug connections (GNOME extensions, Wayland, X11, OpenGL, Home), and offscreen GUI execution. Provided bilingual verification records (`documentation/linux-snap-amd64-035-validation_ja.md`, `linux-snap-amd64-035-validation.md`) and JSON verification record.

- Cleaned up superseded Ubuntu and Debian 0.3.4 entries from the README downloads table in favor of 0.3.5 release rows.

- Update macOS Homebrew formula to 0.3.5: Support Python 3.14 environment, add `launch_homebrew.py` launcher passing distribution identifier (`homebrew`) to enable the "Help -> Support Development..." action, generate lean 5.7 MB source archive, and complete verification for `brew install --build-from-source tyamada/tap/folimeld`, `brew test tyamada/tap/folimeld`, and clean uninstallation.

- Update FreeBSD 15.1 aarch64 package to 0.3.5_1: Update ARM64 packaging tools, build `folimeld-0.3.5_1.pkg`, and verify `pkg add` installation, offscreen GUI execution, and active "Support Development..." menu action.

- Update OpenBSD 8.0 arm64 packages to 0.3.5: Extend `tools/build_openbsd_package.py` to support arm64/aarch64 alongside amd64, build `folimeld-0.3.5.tgz` with Python 3.14 and LLVM 22, apply Signify signatures (embedded gzip signature and `SHA256.sig`), and verify `pkg_add` installation, offscreen execution, and active "Support Development..." action.

- Update NetBSD 11.1 aarch64 package to 0.3.5: Extend `tools/build_netbsd_package.py` to support evbarm/aarch64 alongside amd64, build `folimeld-0.3.5.tgz` with Python 3.12, Qt6, and PySide6 6.11.2, and verify `/usr/pkg/sbin/pkg_add` installation, offscreen execution, and active "Support Development..." action.

- Consolidate Ubuntu / Debian / Kali Linux 0.3.5 packaging: Stage verified 0.3.5 DEB (amd64 / arm64) and strict Snap (arm64) packages for release.

- Formulated and executed an update plan to upgrade Debian, Ubuntu, and BSD (FreeBSD, NetBSD, OpenBSD) packages to the Folimeld 0.3.5 baseline. Captured and associated the deterministic source code snapshot ZIP (`Folimeld-source-e550bf65ec95b968ddce59592f3ef4fd9e297a88b9e2b7364413592244a14e8a.zip`), added test suites for BSD version resolution (FreeBSD `0.3.5_1`, NetBSD `0.3.5`, OpenBSD `0.3.5`) and dependency source integrity (`tests/test_bsd_packages.py`, `tests/test_freebsd_package.py`), and verified all 18 tests passed.
  - **Linux (amd64)**: Built Ubuntu 24.04 amd64 DEB package (`folimeld_0.3.5_amd64.deb`, SHA-256: `5b64a696b69cdb7c9fada6e13cd100dd35d76470ecad1408800ee558c4362174`) via WSL2, and verified offscreen GUI initialization, PyMuPDF loading, and standalone binary integrity under both Ubuntu 24.04.4/24.04.5 LTS and Debian 13.6/13.7 (Trixie). Updated and synchronized the README download table to reflect verified latest point releases (Ubuntu 24.04.5 / Debian 13.7).
  - **FreeBSD 15.1 (amd64)**: Built `folimeld-0.3.5_1.pkg` (SHA-256: `16d3d1801acae0f62bf99d89d53f8a679593e5896d1db60d46cc5b57c15946ae`) in the FreeBSD VirtualBox VM, verifying `pkg add -f` update installation and offscreen execution.
  - **NetBSD 11.1 (amd64)**: Built `folimeld-0.3.5.tgz` (SHA-256: `7dc5c7d68e41b5120a9345fd679e5c99d46fcd7b7b50cf4f49e22d55ffec6e6a`) in the NetBSD VirtualBox VM, verifying `pkg_add -u` update installation and offscreen execution.
  - **OpenBSD 8.0 (amd64)**: Built ports packages `folimeld-0.3.5.tgz` (SHA-256: `6d0b68373f380622dc1bbbe4bad4d132648f8974fa7246ca9af0c22db9028e63`) and private dependency `folimeld-mupdf-1.28.2.tgz` (SHA-256: `1d537907faf92f11f2f701f967486c03643097e8dd5dff9199e6c6a6aa87bf8c`) in the OpenBSD VirtualBox VM. Completed signing with `pkg_sign` and `signify` (`SHA256SUMS.txt.sig`), and verified signature-checked `pkg_add -r` update installation and offscreen execution.
  - Recorded verified package information and acceptance results in bilingual guides (`documentation/bsd-035-release-plan_ja.md`, `bsd-035-release-plan.md`).

- Prepared next Microsoft Store release plan (Submission 2 / package version 1.0.2.0) with native Windows 11 ARM64 support, disabled UPX in `Folimeld.spec`, and updated bilingual Store listing copy (What's new) and release planning documentation. Built native Store MSIX packages on x64 and ARM64 hardware (`Folimeld_1.0.2.0_x64.msix`, `Folimeld_1.0.2.0_arm64.msix`), passed static checks (`msix_preflight`), completed source bundle association, and recorded verified package information in the release plan (`windows-store-release-plan.md`) and MSIX acceptance documentation (`windows-store-acceptance.md`). Completed submission to Partner Center (Submission 2) on 2026-11-16 for Certification review. Maintained free-app-only policy with in-app supporter add-ons kept disabled.

- Consolidated and unified the prerequisites, download, installation, and execution guides for all three Windows 11 preview packages (source + uv, `uv tool install`, and Desktop installer) across x86_64 and ARM64 in bilingual READMEs and documentation, with architecture-specific SHA-256 verification and Smart App Control guidance.

- Add three preview packages for Windows 11 ARM64 (such as Copilot+ PCs / Snapdragon X Elite): source + uv edition, `uv tool install` edition, and PyInstaller onedir + Inno Setup Desktop installer edition.
  - Adopt official Python Software Foundation (PSF) signed CPython 3.12.10 ARM64 (`pythonarm64.3.12.10.nupkg`) and native ARM64 uv 0.13.8, establishing an environment setup that prevents unsigned binary block notifications under Windows 11 Smart App Control (SAC).
  - Add native ARM64 support across `install_uv.ps1`, `launch_uv.py`, `folimeld.uv_tool_launcher`, `folimeld.desktop_profile`, `folimeld.uv_tool_profile`, `pyproject.toml`, `Folimeld-desktop.spec`, `tools.desktop_build`, `tools.desktop_compile`, and `tools.uv_tool_build` (PE Machine `0xAA64`, ARM64 CRT 14.52.37029.0).
  - Expand test suite to accept ARM64 environments and safely handle Smart App Control restrictions during testing.

- Add the Windows 11 x86_64 `uv tool install` edition (Pure Python Wheel / GitHub Releases distribution): add `pyproject.toml`, deterministic Wheel and corresponding-source ZIP builder/verifier (`tools.uv_tool_build`), packaged `_resources` resolution (`folimeld.resources`), isolated `%LOCALAPPDATA%\Folimeld-UV-Tool` profile, dedicated `folimeld` / `folimeld-console` entry points validating CPython 3.12.x minor version match plus 14 pinned dependencies with the `Local\Folimeld-UV-Tool` mutex, bilingual documentation, and unit/isolated-install verification.

- Publish the Linux ARM64 strict Snap 0.3.4+fix1 preview after dedicated conversion/save/exit, same-candidate reinstall, confinement and outer-library provenance checks. Record the automatic-update Xorg interruption separately and verify the post-update retry.

- Publish the Linux ARM64 DEB 0.3.4+fix1 preview: image-conversion exit fix, byte-identical rebuild, Ubuntu ARM64 GUI/removal-reinstallation checks, and matching sources for all 210 native files. Debian acceptance uses saved records of the same DEB and was not rerun today. Preserve existing downloads.

- Integrate Linux RPM builds for Fedora, Leap 16.1, Tumbleweed, and AlmaLinux 9, package overwrite refusal, the asynchronous rotated-thumbnail layout fix, and full PyInstaller/LibTIFF LZW notices into main. Synchronize the source version to 0.3.5; existing other-OS downloads remain unchanged.
- Additionally verify the public DEB 0.3.5 on Ubuntu 24.04.4: Mozc conversion, GIO, encrypted-PDF editing/saving and reauthentication, and image import/saving. These additional features were not retested on Debian/Kali.

- Add signed application and private MuPDF dependency packages, matching source, build tools, and bilingual installation instructions for OpenBSD 8.0 / amd64

- Restrict the Windows build DLL search path to required Python, Windows and Git locations; validate native binary provenance and stop builds that collect binaries from unrelated tools
- Embed a Per-Monitor V2 DPI-awareness manifest in the Windows executable; subsequent hardware tests still report a WACK DPI warning, which remains under investigation
- Add Japanese/English Store listing drafts, screenshot plans, publication decisions, and arrival-day Dynabook test instructions with a result template
- Add short-lived signed development MSIX test bundles with source/payload hash verification and separate-PC installation, reporting and scoped cleanup scripts
- Collect checksum-verified OpenSSL/Rust sources and native dependency notices for Windows x64 encryption; add a reproducible collector, integrity tests, and review records
- Encrypt intermediate image-conversion PDFs directly and authenticate them before opening from memory; preserve the current document on authentication or conversion failure and verify temporary-file cleanup
- Encrypt spilled history and temporary save input with AES-256-GCM, keep keys out of files/settings, and release plaintext to PDF processing only after authentication. Test tampering, short writes, abnormal termination, and save-failure recovery; account for encryption metadata in history budgets and update dependency notices
- Add implementation-based Japanese/English privacy policy drafts and pre-publication temporary-data/log checks as work to proceed with while awaiting Microsoft's migration response
- Record MSIX as the Microsoft Store publishing approach; separate development/Store builds and add identity/version preflight validation and static checks of generated MSIX packages. Migration/name handling for the existing EXE/MSI registration and actual MSIX identity details await confirmation
- Move supplementary documentation, verification records, and README images from `docs/` to `documentation/`, updating document links and source ZIP collection
- Standardize documentation filenames as `<base>.md` for English and `<base>_ja.md` for Japanese, updating cross-document links and translation synchronization rules
- Speed up saving large image PDFs by skipping stream deduplication; add a progress dialog and a separate writing process, verifying preservation of edits and history on failure and protection of existing destinations on write failure
- Spill Undo/Redo history exceeding the 128 MiB memory budget to local temporary files up to 1 GiB, enabling history for large documents; release unused temporary history on document close and history branching
- Separate thumbnail management into a dedicated class and optimize viewport searches and movement of contiguous page selections
- Add dependency version constraints for distribution builds and CI, unused-code checks, type checks for the model and history layers, and bounded local error logs
- Detect broken pipes when image conversion exits without returning a result on Windows, avoiding an indefinite wait

- Add File → Exit; show all file types in the image folder picker and add shortcuts to configured OneDrive folders on Windows

- Import image folders as new PDFs with ascending or descending name, creation-time, or modification-time sorting, exclusions, page sizes, progress, and cancellation

- Record whether Undo/Redo actually ran in performance measurements, and document three runs each for three image PDFs and successful CI on all three operating systems
- Limit thumbnails for large PDFs to the viewport and nearby pages, releasing off-screen images and rendering them again when scrolling; normally retain up to 64 thumbnails and retain all pages for documents with 64 pages or fewer
- Resynchronize thumbnails with the replacement PDF after saving, edit rollback, or closing Document Properties
- Add document scrolling and retained thumbnail counts to performance measurements, comparing a 1,000-page PDF before and after the changes with three runs each
- Strengthen PDF operation validation and edit error reporting, and verify history and save-state preservation after failures
- Reorder a single page with one move and yield between thumbnail renders after approximately 16 ms
- Add test CI for Windows, Linux, and macOS, static checks, a PDF performance measurement tool, and pre-release verification instructions
- Preserve edits and Undo/Redo history after save failures so saving can be retried; prevent temporary filename collisions and clean up temporary files on failure
- Fix inconsistencies between Document Properties and saved cover settings for continuous two-column layouts
- Reuse thumbnails and render them in small batches, prioritizing the visible area; rerender only affected pages after rotation
- Limit PDF data in Undo and Redo history to a combined 128 MiB, removing older history first

## 0.3.7 Linux / BSD amd64 previews (all 10 targets) - 2026-11-22

- Publish all 10 Linux and BSD amd64 (`x86_64`) targets from commit `01501d7125419007420f2adb1cd503969684dacb` (`release/linux-bsd-amd64-0.3.7`) as Pre-releases while preserving `latest` (`macos-source-v0.3.5`) and existing 0.3.5 / ARM64 downloads. Redownload all 42 assets across all 10 Releases over unauthenticated HTTPS and verify exact byte sizes and SHA-256 hashes.
  - **Linux DEB / strict Snap**: [`linux-deb-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.3.7) (verified upgrade install and offscreen launch on Ubuntu 24.04.5, Debian 13.7, and Kali Rolling 2026.3 WSL2), [`linux-snap-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-amd64-v0.3.7) (verified `snap install --dangerous` and offscreen launch on Ubuntu 24.04.5).
  - **Linux RPM**: [`opensuse-tumbleweed20261110-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed20261110-amd64-v0.3.7), [`opensuse-leap161-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-amd64-v0.3.7), [`fedora44-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/fedora44-amd64-v0.3.7), [`fedora45-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/fedora45-amd64-v0.3.7), [`almalinux9-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-amd64-v0.3.7) (verified install and offscreen launch in each distribution's Test WSL2).
  - **BSD**: [`freebsd-v0.3.7_1`](https://github.com/tyamada/Folimeld/releases/tag/freebsd-v0.3.7_1) (verified `pkg add -f` and offscreen launch in FreeBSD 15.1 VM), [`netbsd-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/netbsd-v0.3.7) (verified `pkg_add -u` and offscreen launch in NetBSD 11.1 VM), [`openbsd-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/openbsd-v0.3.7) (verified Signify signing, `signify -V`, `pkg_add -r`, and offscreen launch in OpenBSD 8.0 VM).

## 0.3.7.0 Windows x64 Desktop installer preview / 0.3.7 source + uv preview - 2026-11-22

- Publish the [Windows 11 x64 Desktop installer preview 0.3.7.0](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-v0.3.7.0-preview.1) (12 assets) and [Windows 11 x64 source + uv preview 0.3.7](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-v0.3.7-preview.1) (4 assets) from commit `6841276fa3de03b039076c91cf947c8198c757df` (`release/windows-x64-0.3.7-preview.1`) as Pre-releases while preserving `latest` (`macos-source-v0.3.5`) and existing 0.3.5 downloads. Redownload all 16 public assets over unauthenticated HTTPS and verify exact byte sizes and SHA-256 hashes.
- Bring post-0.3.5 changes to both distribution channels, including the PDF close action, modeless empty-document prompt, and on-demand sample manga PDF downloads (“Open sample PDF…”) with SHA-256 verification and editable working copies.
- For Desktop installer 0.3.7.0, verify installer blocking while `Local\Folimeld-Desktop` mutex is held (exit code 1), non-elevated fresh install with all 201 payload files matching `payload-review.json` SHA-256, same-version overwrite refusal (exit code 7), frozen `FolimeldDesktop.exe` launch / duplicate-launch rejection (exit code 1) / clean exit (exit code 0), and `unins000.exe` removal preserving `%LOCALAPPDATA%\Folimeld-Desktop`.
- For source + uv 0.3.7, verify ZIP SHA-256 check, fresh extraction, `install_uv.ps1` setup with pinned CPython 3.12.16 / uv 0.13.8 / 14 dependencies and `uv pip check`, online sample catalogue retrieval and verified Japanese manga PDF download/save/reopen, GUI launch via `launch_uv.py`, and isolated logging.
- Live three-worker PID observation, upgrade/rollback from 0.3.5 / 0.3.5.0, coexistence with production Microsoft Store install, multi-DPI/multi-monitor scaling, and ARM64 remain unverified. This is not an update to Microsoft Store 1.0.1.0.

## 0.3.7 preview.1 Windows x64 uv tool install preview - 2026-11-21

- Publish the [Windows 11 x64 uv tool install edition 0.3.7 preview.1](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-v0.3.7-preview.1) as a Pre-release, preserving Latest and existing 0.3.5/0.3.6 downloads. Redownload all ten public assets, including the Wheel, corresponding source, manifests, dependency lock and notices, and verify their sizes and SHA-256.
- Add one-book-at-a-time sample manga PDF downloads through “Open sample PDF…” in the File menu or empty-document prompt. Include a language filter defaulting to the app/system language, newest-first (default)/episode-one-first ordering, and copyright/CC BY 4.0 attribution. Verify downloaded PDFs with SHA-256 and open separate working copies. PDFs are not bundled; the first download requires internet access. Verified originals can be reused offline.
- Verify installation into a fresh isolated uv tool environment, GUI launch, online catalogue retrieval, one Japanese manga download/verification, eight-page display, Save As, reopen and exit. Fresh three-worker PID observation, upgrade/rollback, Store coexistence, mixed DPI and ARM64 remain unverified for this candidate.
- Continue recommending Microsoft Store for everyday use. Store version 1.0.1.0 does not include this download feature; this is not a Store update. ARM64 uv tool install guidance remains on the existing 0.3.5 release.

## 0.3.5.0 Windows x64 Desktop installer preview - 2026-11-16

- Publish the [Windows 11 x64 Desktop installer preview](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-v0.3.5.0-preview.1) (PyInstaller onedir + Inno Setup 7.1.1) as a Pre-release while preserving `latest`. Distribute 12 assets (Setup EXE, matching source ZIP, payload review ledger, internal source manifest, commit association, Installed-packages, third-party notices, dependency sources ledger, English/Japanese CRT user notices, compile result, and SHA256SUMS) and verify public redownload sizes and SHA-256 hashes for all 12 files.
- Verify the Microsoft Runtime-scoped consent page and original RTF hash guard, unused Qt module exclusion, canonical 7-file CRT normalization, `Local\Folimeld-Desktop` mutex protection, and isolated `%LOCALAPPDATA%\Folimeld-Desktop` settings/logs. Verify installer blocking while mutex is held, non-elevated fresh install with all 201 installed files matching `payload-review.json` SHA-256, same-version overwrite refusal, frozen `FolimeldDesktop.exe` CLI PDF launch, Per-Monitor V2 DPI, duplicate-launch rejection, clean exit, and `unins000.exe` removal preserving user settings.

## 0.3.5 Windows x64 uv tool install preview - 2026-11-16

- Publish the [Windows 11 x86_64 uv tool install preview](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-v0.3.5-preview.1) (Pure Python Wheel / GitHub Releases distribution) as a Pre-release while preserving `latest`. Distribute 10 assets (Wheel, dependency lock, runtime profile, matching source ZIP, internal manifest, commit association, third-party notices, dependency sources ledger, SHA256SUMS, and release manifest) and verify public redownload sizes and SHA-256 hashes for all 10 files.
- Implement `pyproject.toml`, deterministic Wheel and corresponding-source ZIP builder/verifier (`tools.uv_tool_build`), packaged `_resources` resolution (`folimeld.resources`), isolated `%LOCALAPPDATA%\Folimeld-UV-Tool` profile, and dedicated `folimeld` / `folimeld-console` entry points validating CPython 3.12.x minor version match plus 14 pinned dependencies with the `Local\Folimeld-UV-Tool` mutex. Verify isolated `uv tool install`, real GUI PDF editing, image conversion, all 3 spawned workers, Per-Monitor V2 DPI, settings persistence across restart, mutex duplicate-launch rejection, and non-interference with other editions and registry entries.

## 0.3.5 Windows x64 uv preview - 2026-11-15

- Publish the [Windows 11 x64 source + uv preview](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-v0.3.5-preview.1) as a Pre-release, with a source ZIP, internal manifest, source commit association and SHA-256 checksums. Microsoft Store remains the standard Windows distribution channel.
- Pin CPython 3.12.16, uv 0.13.8 and fourteen dependencies, with dedicated settings and log storage. Verify fresh installation from the release candidate ZIP, regular launch, PDF display/Save As/reopening, image conversion/saving, start/end of all three workers and settings persistence after restart. All four files downloaded from the published Release match their expected sizes and SHA-256 hashes.
- Production Store coexistence, cross-version updates/rollback, multiple display scales/monitor transitions and effectiveness against the known crash remain unverified.

## 0.3.5 Kali ARM64 preview - 2026-11-14

- Publish [Kali2026.3 ARM64 DEB0.3.5](https://github.com/tyamada/Folimeld/releases/tag/kali-arm64-v0.3.5). Fresh ARM64 checks cover PDF editing/image conversion/save,purge/reinstall preserving documents/settings,and minimum-dependency startup. Normal-user Xorg/IceWM,all3GUI exits0.
- 410tests/69subtests pass,9skip;ruff passes. Verify1011inputs,173AArch64 members,30corresponding source packages and all16public redownloads. CFFI built from official source with dynamic Kali libffi;219upstream tests pass. ELF/DEB match across two output roots. Unsigned GitHub preview,glibc>=2.43. Other versions/current rolling,physical ARM,full desktops/Wayland/IME/upgrades untested. Preserve prior releases/latest.

## 0.3.5 openSUSE Tumbleweed ARM64 preview - 2026-11-14

- Publish [Tumbleweed20261111 ARM64 RPM0.3.5-1](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed-arm64-v0.3.5). Normal-user Xorg/IceWM with SELinux Enforcing;all3GUI exits0. Verify PDF editing/image conversion/save,full removal/reinstall preserving documents/settings,and minimum-dependency startup.
- 410tests/69subtests pass,9skips;ruff passes;ELF matches across two output roots. Verify1001inputs,201AArch64 members,32signed SRPMs and all16public redownloads. Unsigned GitHub preview,glibc>=2.44. Other snapshots/physical ARM/Wayland/IME/cross-version updates untested. Minimal desktop requires added fonts for CJK glyphs. Preserve previous releases/latest.

## 0.3.5 openSUSE Leap 16.1 ARM64 preview - 2026-11-13

- Publish [Leap16.1 ARM64 RPM0.3.5-1](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-arm64-v0.3.5). Fresh ARM64 checks cover installation, PDF editing/image conversion/save, full removal/reinstall with document/settings preservation and minimum-dependency startup. SELinux Enforcing; all 3 GUI runs exited 0.
- Verify 410 passed/9 skipped/69 subtests, identical ELF across two output roots,999inputs, 202AArch64 native members (105 official-wheel / 95 signed OS payload / 2 source-built fixed Brotli), 32 exact signed SRPMs and all 16 public redownloads. Unsigned GitHub preview, glibc>=2.40. Physical ARM/Wayland/IME/cross-version updates untested. Preserve prior releases/latest.

## 0.3.5 AlmaLinux 9 ARM64 preview - 2026-11-13

- Publish [AlmaLinux9.8 ARM64 RPM0.3.5-2](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-arm64-v0.3.5). Source-build Qt/PySide6.11.2 on glibc2.34 with required modules only; omit Qt standard translation catalogs, include app translations. Revision2 fixes the minimum-root OpenGL dependency.
- Verify editing/save, image PDF, full removal/reinstall with document/settings preservation,3normal GUI exits and minimum dependency startup on an ARM64 execution VM.410passed/9skipped/69subtests;994inputs,163native members,39signed SRPMs and public redownloads of all16attachments matched. Two app roots sharing one Qt SDK yield identical ELF; RPM times differ. Unsigned preview accepted on9.8 only; physical ARM/Wayland/IME/cross-version updates untested. Preserve prior releases/latest.

## 0.3.5 Fedora 45 ARM64 preview - 2026-11-13

- Publish [Fedora45 ARM64 RPM 0.3.5-1](https://github.com/tyamada/Folimeld/releases/tag/fedora45-arm64-v0.3.5). Fresh ARM64 checks cover installation, editing/save, image PDF, full removal/reinstall with document/settings preservation and minimum-dependency startup. SELinux remained Enforcing; all 3 GUI runs exited normally.
- Verify 409 passing Fedora ARM64 tests/9 skipped/67 subtests, identical ELF from two output roots on one VM, 981 inputs/200 AArch64 native members, 34 signed source RPMs and public redownloads of all 16 attachments. RPM header times differ. Unsigned GitHub preview; physical ARM/Wayland/IME/cross-version upgrade remain untested. Preserve existing downloads and latest.

## 0.3.5 Fedora 44 ARM64 preview - 2026-11-13

- Publish [Fedora44 ARM64 RPM 0.3.5-1](https://github.com/tyamada/Folimeld/releases/tag/fedora44-arm64-v0.3.5). Fresh ARM64 checks cover installation, editing/save, image PDF, full removal/reinstall with document/settings preservation and minimum-dependency startup. SELinux remained Enforcing; all 3 GUI runs exited normally.
- Verify 409 passing Fedora ARM64 tests/9 skipped/67 subtests, identical ELF from two output roots on one VM, 974 inputs/200 AArch64 native members, 34 signed source RPMs and public redownloads of all 16 attachments. RPM header times differ. Unsigned GitHub preview; physical ARM/Wayland/IME/cross-version upgrade remain untested. Preserve existing downloads and latest.

## 0.3.5 Linux strict Snap ARM64 preview - 2026-11-13

- Publish [ARM64 strict Snap 0.3.5 for Ubuntu24.04](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-arm64-v0.3.5). Fresh Snap-specific checks cover editing, image conversion/save, clean exits, old-version update, same-candidate reinstall and document/settings preservation. Record AppArmor enforce, Seccomp2 and limited allow/deny probes.
- Verify 409 passing ARM64 tests/9 skipped, byte-identical Snaps from separate build roots on one VM, matching materials for 968 inputs/210 internal and 11 outer native files, and public redownload checks of all 16 assets. Full removal/reinstallation, IME/Wayland/physical hardware remain untested. Publish as a GitHub asset without a Snap Store assertion; preserve existing downloads and latest.

## 0.3.5 Linux DEB ARM64 preview - 2026-11-13

- Publish [ARM64 DEB 0.3.5 for Ubuntu 24.04 / Debian 13](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.3.5). Fresh checks on both OSes cover major PDF editing, image conversion, clean exits, removal/reinstallation and document/settings preservation; verify saved page order, rotation and image pixels.
- Record 409 passing ARM64 tests/9 skipped, minimal-Ubuntu startup, byte-identical DEBs from separate build roots on the same VM, matching materials for 961 inputs/210 AArch64 files, and post-publication redownload checks of all 16 assets. IME/Wayland/physical hardware/encryption and forms GUI were not retested. Preserve existing downloads and latest.

## 0.3.5 Linux DEB amd64 preview - 2026-11-13

- Publish an [amd64 DEB preview](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.3.5) verified for updates, removal/reinstallation, startup, and Japanese PDF rotation/undo in dedicated Ubuntu 24.04.4, Debian 13.6, and Kali Rolling 2026.3 WSL2/WSLg environments. Ubuntu additionally passed editing, saving/reopening, and minimal-chroot startup.
- Verify 870 source inputs, 214 native entries, 61 matching Ubuntu sources, 53 signed Sources indexes, and 12 public attachments. State that IME/GIO/encrypted-PDF/image GUI tests were not repeated; preserve existing 0.3.4, ARM64, Snap, and latest.

## 0.3.5 openSUSE Tumbleweed 20261110 amd64 preview - 2026-11-13

- Publish the amd64 RPM 0.3.5-1.tw20261110 verified in dedicated WSL2/WSLg environments as a [GitHub preview release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed20261110-amd64-v0.3.5). Verify major GUI workflows, Japanese filename saving/GIO, Mozc input, encrypted PDFs, image PDFs, updates, removal/reinstallation, and fresh minimal-installroot startup.
- Fix 864 matching inputs in a dedicated source commit; verify 206 distributed native entries, 35 signature-verified source RPMs and 11 attachments. The minimal root uses regular rolling repositories with chroot, not an independent boot of a pinned 20261110 environment. Other snapshots, conventional desktops, ARM64, and migration from public 0.3.4 remain unverified. Preserve existing Releases and latest.

## 0.3.5 openSUSE Leap 16.1 amd64 preview - 2026-11-13

- Publish the amd64 RPM (0.3.5-1) verified in dedicated WSL2/WSLg environments as a [GitHub preview release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-amd64-v0.3.5). Verify PDF editing, Japanese filename saving/GIO reopening, encrypted PDFs, image PDFs, Mozc Japanese input, updates, removal/reinstallation, and fresh minimal-installroot startup.
- Fix 858 matching source inputs in a dedicated commit. Verify 209 distributed native entries, 36 signature-verified source RPMs and 11 attachments. Conventional desktops, ARM64, Tumbleweed, and migration from public Ubuntu/Debian 0.3.4 are outside the verified scope. Document synthetic-input failures/retests and provenance limits; preserve existing downloads and latest.

## 0.3.5 Fedora 44 amd64 preview - 2026-11-13

- Publish the amd64 RPM (0.3.5-2), verified in dedicated Fedora 44 WSL2/WSLg environments, as a [GitHub preview release](https://github.com/tyamada/Folimeld/releases/tag/fedora44-amd64-v0.3.5). Verify PDF editing, Japanese filename saving/reopening, encrypted PDFs, image PDFs, Japanese input, GIO, updates, removal/reinstallation, and fresh minimal-installroot startup.
- Verify 822 matching source inputs, 207 distributed native entries, 37 signature-verified source RPMs and 11 attachments. Conventional desktops, ARM64, and migration from public Ubuntu/Debian 0.3.4 remain unverified. Preserve existing downloads and latest.

## 0.3.5 Fedora 45 amd64 preview - 2026-11-13

- Publish an amd64 RPM (0.3.5-2) verified on Fedora 45 WSL2/WSLg as a [GitHub preview release](https://github.com/tyamada/Folimeld/releases/tag/fedora45-amd64-v0.3.5) (Japan time).
- Verify PDF editing, Japanese filename saving and reopening, password-protected PDFs, image PDFs, Japanese input, GIO, updates, removal/reinstallation, and offscreen startup in a fresh minimal-dependency installroot. Conventional desktops, Fedora 44, ARM64, and migration from public Ubuntu/Debian 0.3.4 remain untested.
- Freeze 785 matching source inputs in a dedicated commit and attach 11 files including dependency sources, third-party notices, verification records, known limitations, and SHA-256 checksums. The RPM and checksums are unsigned. Preserve existing downloads and the latest release.

## 0.3.5 AlmaLinux 9 amd64 preview - 2026-11-12

- Publish the amd64 RPM (0.3.5-5), verified on AlmaLinux 9.8 under WSL2/WSLg, as a preview in the [GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-amd64-v0.3.5).
- Verify PDF editing, Save As with Japanese filenames, reopening, Japanese input, upgrades between candidates, removal/reinstallation, and minimal-dependency startup. Conventional desktops, ARM64, AlmaLinux 10, and migration from public Ubuntu/Debian 0.3.4 remain untested.
- Include the thumbnail layout fix and supplemental PyInstaller, LibTIFF LZW, ICU, and Qt/MuPDF notices. Attach matching source, dependency-source materials, verification records, known limitations, and SHA-256 checksums. Retain existing Ubuntu/Debian 0.3.4 distributions and releases for other operating systems.

## 0.3.4 - 2026-11-10

- Released Folimeld 0.3.4 for Linux on November 10, 2026.
- Published amd64 and ARM64 DEB packages for Ubuntu 24.04 and Debian 13, and amd64 and ARM64 Snap packages for Ubuntu 24.04.
- Matching source archives and SHA-256 checksums are available in the [Linux 0.3.4 GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/linux-v0.3.4).

## 0.3.3_1 FreeBSD ARM64 preview - 2026-11-10

- Published the Folimeld 0.3.3 package revision 1 preview for FreeBSD 15.1 ARM64 (aarch64).
- Verified installation and operation in an Xorg desktop session on a MacBook Air M5 using QEMU with HVF.
- The package, matching source, and installation instructions are available in the [FreeBSD ARM64 GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/freebsd-aarch64-v0.3.3_1).

## 1.0.1.0 - 2026-11-09

- Released Folimeld 1.0.1.0 for Windows 11 (x64) on November 9, 2026. It is available for free on the Microsoft Store in Japan and the United States. [Microsoft Store (Japan)](https://apps.microsoft.com/detail/9P5X2JFZRJC3?hl=ja-JP&gl=JP) · [Microsoft Store (United States)](https://apps.microsoft.com/detail/9P5X2JFZRJC3?hl=en-US&gl=US)

## 0.3.3 - 2026-09-09

- Build distribution deb packages on Ubuntu 22.04 to support Ubuntu 22.04 and later, and complete the X11 dependency declarations
- Move full license texts and third-party notices from the About dialog to a dedicated dialog, and add Licenses to the Help menu
- Verify Windows EXE / MSIX and Linux deb / Snap builds on ARM64
- Fix line endings in Linux scripts, the Snap output location, and the font configuration dependency on minimal Debian installations
- Add build-time source snapshots and records linking distribution artifacts to their sources, and fix the recorded source ZIP filename

## 0.3.2 - 2026-09-07

- Fix the About dialog so it works during normal startup even when package metadata for WinRT or other dependencies is unavailable
- Add copyright information, full license texts, third-party notices, and a source code link to the About dialog
- Bundle license documents and dependency notices in builds for all operating systems

## 0.3.1 - 2026-09-06

- Immediately update the page display description and layout change guidance when the cover page checkbox changes
- Add Page display to the Details tab in Document Properties and display a live explanation of the selected page layout
- Align the page display description to the top and fix a translation error when selecting a cover page

## 0.3.0 - 2026-09-04

- Change the project license to GNU Affero General Public License v3.0
- Centralize the application version and automatically apply it to metadata for each package format
- Add a new Folimeld application icon and images for each operating system and Microsoft Store
- Move PDF file associations to the MSIX manifest
- Support building x64 MSIX packages for Microsoft Store
- Add ARM64 MSIX build instructions and detection of architecture mismatches
- Reorganize the README for publication on GitHub and move development instructions and the changelog into separate documents

## 0.2.5 - 2026-09-03

- Improve scrolling behavior

## 0.2.4 - 2026-08-31

- Add Ubuntu support

## 0.2.3 - 2026-08-31

- Support automatic PDF version changes

## 0.2.2 - 2026-08-30

- Set up macOS build instructions, icons, and signing

## 0.2.1 - 2026-08-30

- Safely disable Windows-specific operations on macOS

## 0.2.0 - 2026-08-30

- Rename the application to Folimeld

## 0.1.0 - 2026-08-29

- Initial release
