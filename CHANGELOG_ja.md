# 変更履歴

[日本語](CHANGELOG_ja.md) | [English](CHANGELOG.md)

## 未リリース

- macOS Homebrew、Linux ARM64 全 10 種（DEB・strict Snap・Flatpak・Arch Linux ARM・Kali・openSUSE Leap 16.1・openSUSE Tumbleweed・Fedora 44・Fedora 45・AlmaLinux 9.8）、および BSD ARM64 3 種（FreeBSD 15.1 aarch64・OpenBSD 8.0 arm64・NetBSD 11.1 aarch64）のパッケージを **0.7.0**（75 言語 UI 対応）へ更新・公開:
  - **macOS Homebrew (`macos-source-v0.7.0`)**: `folimeld-0.7.0-source.tar.gz`（SHA-256: `c2ad249a9c6c6cccfbe0f8d8faa4c927ff7333f7b8a6a7d84c4932d7f026bca1`）を公開し、`tyamada/homebrew-tap` の `Formula/folimeld.rb`（`46e0d50`）を 0.7.0 へ更新。`brew install --build-from-source`・`brew test`・`pip check`・全 75 言語読込・Sponsors メニュー有効化を検証（[検証記録](documentation/macos-homebrew-070-verification.txt)）。
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.7.0`)・strict Snap ARM64 (`linux-snap-arm64-v0.7.0`)**: `folimeld_0.7.0_arm64.deb`（SHA-256: `8d248c0b31ccbc59174e7fae729f1b3ae400dc9e5eca1aa8a2d6d4ec8e29305f`）および `folimeld_0.7.0_arm64.snap`（SHA-256: `c4fa9a8537a9396e8a29e775f91807966e9c0b7435bd04658f8b527d148129fe`）をビルド・公開し、導入およびオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-070-verification.txt)）。
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.7.0`)**: `folimeld_0.7.0_arm64.flatpak`（SHA-256: `67796f259d7719283ffb4ad7f714248af82963c8c1b8552e7e8d3ee44ca59c3b`、Freedesktop 25.08 / Python 3.13 / aarch64）をビルド・公開し、サンドボックス内での全 75 言語読込・AES-256 暗号化 PDF・画像 PDF 化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-flatpak-arm64-070-verification.txt)）。
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.7.0`)**: `folimeld-0.7.0-1-any.pkg.tar.xz`（SHA-256: `b5cca4af589450fbbc1f5e6f363634b39584f40aa820e5d787c5b08ea7434c77`）をビルド・公開し、`pacman -U` 導入・全 75 言語読込・PySide6 初期化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-arch-aarch64-070-verification.txt)）。
  - **Linux ARM64 6 ディストリ**: `kali-arm64-v0.7.0`、`opensuse-leap161-arm64-v0.7.0`、`opensuse-tumbleweed-arm64-v0.7.0`、`fedora44-arm64-v0.7.0`、`fedora45-arm64-v0.7.0`、`almalinux9-arm64-v0.7.0` を各 ARM64 VM 上でビルド・更新導入およびオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-distros-070-verification.txt)）。
  - **BSD ARM64 3 種**: `freebsd-aarch64-v0.7.0_1`（`folimeld-0.7.0_1.pkg`、SHA-256: `0154de373bad33ccf820bba3cec2cd6fa74df5d3eabb6fe75edb97df08aebe59`、[検証記録](documentation/freebsd-151-aarch64-070-verification.txt)）、`openbsd-aarch64-v0.7.0`（Signify 署名済み `folimeld-0.7.0.tgz`、SHA-256: `b4420ff008dafeae26022e6a85bdf3e6ce12386aedd61a4d52e20d5753f51d73`、[検証記録](documentation/openbsd-80-arm64-070-verification.txt)）、`netbsd-aarch64-v0.7.0`（`folimeld-0.7.0.tgz`、SHA-256: `503dd8dca694f2322db17e6fed9c4ce0c26a3034e6a518120abec85623265984`、[検証記録](documentation/netbsd-111-aarch64-070-verification.txt)）をビルド・公開し、全 75 言語読込・MuPDF 1.28.2・Sponsors メニュー有効化を確認。
  - 日英 README（`README_ja.md` / `README.md`）および 75 言語 GitHub Pages（`docs/`）の該当リンクと版番号を 0.7.0 へ同期。

- **0.7.0 75言語UI対応・GitHub Pages 75言語化（975ページ）**（Android Utility `1.2.24` 72言語＋Android Viewer `2.1.64` 74言語の和集合と完全パリティ達成）:
  - **UI翻訳を62言語から75言語へ拡充**（`locales/*.json`, `folimeld/i18n.py`）: 新規13言語（各191キー＋標準ダイアログボタンラベル）を追加。東南アジア・南アジア 4言語（`my` ビルマ語・`km` クメール語・`lo` ラオ語・`si` シンハラ語）、コーカサス・中央アジア・東アジア 4言語（`hy` アルメニア語・`mn` モンゴル語・`uz` ウズベク語・`ky` キルギス語）、欧州 5言語（`eu` バスク語・`gl` ガリシア語・`be` ベラルーシ語・`ru` ロシア語・`rm` ロマンシュ語）を網羅。
  - **GitHub Pages（`docs/`）を 75言語・975ページへ拡充**（`tools/sync_pages_i18n.py`, `tools/pages_i18n_copy_ext.json`, `tests/test_pages_i18n.py`）: 全13セクション×75言語（975ページ）を整備し、全ページで 75言語＋`x-default` の `hreflang` と `<select>` 言語スイッチャーを同期。
  - **i18n品質ゲートを更新**（`tests/test_i18n.py`, `tests/test_v040_features.py`）: 全75言語でのキー網羅性・フォーマットプレースホルダ一致・英語残存監査・検索付き言語選択ダイアログを CI で自動検証。

- macOS Homebrew、Linux ARM64 全 10 種（DEB・strict Snap・Flatpak・Arch Linux ARM・Kali・openSUSE Leap 16.1・openSUSE Tumbleweed・Fedora 44・Fedora 45・AlmaLinux 9.8）、および BSD ARM64 3 種（FreeBSD 15.1 aarch64・OpenBSD 8.0 arm64・NetBSD 11.1 aarch64）のパッケージを **0.6.0**（62 言語 UI・RTL・言語検索ダイアログ対応）へ更新・公開:
  - **macOS Homebrew (`macos-source-v0.6.0`)**: `folimeld-0.6.0-source.tar.gz`（SHA-256: `2bae70fa4a08195a3f1996a46a9f76df830c71153b000098785d936fab02769a`）を公開し、`tyamada/homebrew-tap` の `Formula/folimeld.rb`（`d832ce3`）を 0.6.0 へ更新。`brew install --build-from-source`・`brew test`・`pip check`・全 62 言語読込・Sponsors メニュー有効化を検証（[検証記録](documentation/macos-homebrew-060-verification.txt)）。
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.6.0`)・strict Snap ARM64 (`linux-snap-arm64-v0.6.0`)**: `folimeld_0.6.0_arm64.deb`（SHA-256: `083db1275d67ec15ab2e0f5a24571b06a26bf00c76ef3f73454829c1dc6a1cd6`）および `folimeld_0.6.0_arm64.snap`（SHA-256: `1eb48d87af1ac647b2172177238e90b983ad753d7f2f12df53f374328da2a7cb`）をビルド・公開し、導入およびオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-060-verification.txt)）。
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.6.0`)**: `folimeld_0.6.0_arm64.flatpak`（SHA-256: `7b6acc9c9eadf7f599159ba03c392a2b1ca7bacc5bea87562a66883e4e586817`、Freedesktop 25.08 / Python 3.13 / aarch64）をビルド・公開し、サンドボックス内での全 62 言語読込・AES-256 暗号化 PDF・画像 PDF 化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-flatpak-arm64-060-verification.txt)）。
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.6.0`)**: `folimeld-0.6.0-1-any.pkg.tar.xz`（SHA-256: `76a32804eba15fd78f5aff0b0e67726c4dec09ba418453629377ba270e707088`）をビルド・公開し、`pacman -U` 導入・全 62 言語読込・PySide6 初期化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-arch-aarch64-060-verification.txt)）。
  - **Linux ARM64 6 ディストリ**: `kali-arm64-v0.6.0`、`opensuse-leap161-arm64-v0.6.0`、`opensuse-tumbleweed-arm64-v0.6.0`、`fedora44-arm64-v0.6.0`、`fedora45-arm64-v0.6.0`、`almalinux9-arm64-v0.6.0` を各 ARM64 VM 上でビルド・更新導入およびオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-distros-060-verification.txt)）。
  - **BSD ARM64 3 種**: `freebsd-aarch64-v0.6.0_1`（`folimeld-0.6.0_1.pkg`、SHA-256: `b270299719e9a13fbeadcd5702fd68a24ae940a85aee3c719796bb860c6f9b8c`、[検証記録](documentation/freebsd-151-aarch64-060-verification.txt)）、`openbsd-aarch64-v0.6.0`（Signify 署名済み `folimeld-0.6.0.tgz`、SHA-256: `210faedaf35d7c7e3c3cd1ca4ef02917980ca3324d57730b8b6ff5c5a4f4cd69`、[検証記録](documentation/openbsd-80-arm64-060-verification.txt)）、`netbsd-aarch64-v0.6.0`（`folimeld-0.6.0.tgz`、SHA-256: `0a0b4ba732e415f4cfea1eb3546744e4f5f7163a5c5e95a7c5e659d29a08fc25`、[検証記録](documentation/netbsd-111-aarch64-060-verification.txt)）をビルド・公開し、全 62 言語読込・MuPDF 1.28.2・Sponsors メニュー有効化を確認。
  - 日英 README（`README_ja.md` / `README.md`）および 62 言語 GitHub Pages（`docs/`）の該当リンクと版番号を 0.6.0 へ同期。

- **0.6.0 62言語UI対応・RTLレイアウト対応・検索付き言語選択ダイアログ**（Android Utility `1.2.23` 61言語＋Android Viewer `2.1.47` `pt-PT` との完全パリティ達成）:
  - **UI翻訳を31言語から62言語へ拡充**（`locales/*.json`, `folimeld/i18n.py`）: 新規31言語（各191キー＋標準ダイアログボタンラベル）を追加。欧州LTR 12言語（`hr`・`bg`・`sl`・`lt`・`lv`・`et`・`is`・`sr`・`mk`・`sq`・`ca`・`pt_PT`）、南アジアLTR 8言語（`bn`・`ta`・`mr`・`te`・`gu`・`kn`・`ml`・`pa`）、コーカサス・中央アジア・アフリカLTR 7言語（`ka`・`kk`・`az`・`sw`・`af`・`zu`・`am`）、RTL 4言語（`ar`・`he`・`fa`・`ur`）を網羅し、`iw` → `he` および `pt-PT` / `pt_PT` → `pt_PT` のロケール正規化を追加。
  - **RTL（右から左）レイアウト自動適用**（`folimeld/i18n.py`, `folimeld/app.py`）: `ar`・`he`・`fa`・`ur` 起動時に `QApplication.setLayoutDirection(Qt.LayoutDirection.RightToLeft)` を自動適用。
  - **検索付き言語選択ダイアログを追加**（`folimeld/language_dialog.py`, `folimeld/app.py`）: `設定 → 言語` をフラットなサブメニューから検索付きダイアログへ改善。ネイティブ言語名・英語名・言語コード（`pt-pt` 等のハイフン表記を含む）で即座に絞り込み・選択可能。
  - **i18n品質ゲートを強化**（`tests/test_i18n.py`, `tests/test_v040_features.py`）: 全62言語でのキー網羅性・フォーマットプレースホルダ一致・英語残存監査・RTL判定・`LanguageDialog` 検索テストを CI へ組み込み。
  - **GitHub Pages（`docs/`）を 62言語・806ページへ拡充**（`tools/sync_pages_i18n.py`, `tools/pages_i18n_copy_ext.json`, `docs/assets/site.css`, `tests/test_pages_i18n.py`）: 全13セクション×62言語（806ページ）を整備し、`<nav>` の言語切替を `<select>` ドロップダウン化、RTL 4言語（`ar`・`he`・`fa`・`ur`）の `dir="rtl"` および論理レイアウト CSS に対応。

- macOS Homebrew、Linux ARM64 全 10 種（DEB・strict Snap・Flatpak・Arch Linux ARM・Kali・openSUSE Leap 16.1・openSUSE Tumbleweed・Fedora 44・Fedora 45・AlmaLinux 9.8）、および BSD ARM64 3 種（FreeBSD 15.1 aarch64・OpenBSD 8.0 arm64・NetBSD 11.1 aarch64）のパッケージを **0.5.0**（31 言語 UI 対応）へ更新・公開:
  - **macOS Homebrew (`macos-source-v0.5.0`)**: `folimeld-0.5.0-source.tar.gz`（SHA-256: `010e5da695b5f13dcfc56c3c5887cfa74a95ed8feddf85767c5adb1e701e7860`）を公開し、`tyamada/homebrew-tap` の `Formula/folimeld.rb`（`0cfd67b`）を 0.5.0 へ更新。`brew install --build-from-source`・`brew test`・`pip check`・全 31 言語読込・Sponsors メニュー有効化を検証（[検証記録](documentation/macos-homebrew-050-verification.txt)）。
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.5.0`)・strict Snap ARM64 (`linux-snap-arm64-v0.5.0`)**: `folimeld_0.5.0_arm64.deb`（SHA-256: `d69a4ba38eb27e297d1cd78cb9c7b6296088186e78597f1683a747f5066b574f`）および `folimeld_0.5.0_arm64.snap`（SHA-256: `98a226b3c2ffd9355143fb73113cc1656ec5ab8f75c60437472ec2b1df78d052`）をビルド・公開し、導入およびオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-050-verification.txt)）。
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.5.0`)**: `folimeld_0.5.0_arm64.flatpak`（SHA-256: `ba0b009ccd0998a7e5da2a12a1211f13e991d4a343cbc08aa6fb5dc5a8a7958a`、Freedesktop 25.08 / Python 3.13 / aarch64）をビルド・公開し、サンドボックス内での全 31 言語読込・AES-256 暗号化 PDF・画像 PDF 化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-flatpak-arm64-050-verification.txt)）。
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.5.0`)**: `folimeld-0.5.0-1-any.pkg.tar.xz`（SHA-256: `9d9d320452dba9f1273bbb16f9e3807586d57f331ba91111d2f007aecf5726f5`）をビルド・公開し、`pacman -U` 導入・全 31 言語読込・PySide6 初期化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-arch-aarch64-050-verification.txt)）。
  - **Linux ARM64 6 ディストリ**: `kali-arm64-v0.5.0`、`opensuse-leap161-arm64-v0.5.0`、`opensuse-tumbleweed-arm64-v0.5.0`、`fedora44-arm64-v0.5.0`、`fedora45-arm64-v0.5.0`、`almalinux9-arm64-v0.5.0` を各 ARM64 VM 上でビルド・更新導入およびオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-distros-050-verification.txt)）。
  - **BSD ARM64 3 種**: `freebsd-aarch64-v0.5.0_1`（`folimeld-0.5.0_1.pkg`、SHA-256: `6fbbc716ec980b461be6d034377efa71a50551d2c62e2b9a0d9cb79fa950f03b`、[検証記録](documentation/freebsd-151-aarch64-050-verification.txt)）、`openbsd-aarch64-v0.5.0`（Signify 署名済み `folimeld-0.5.0.tgz`、SHA-256: `493a83fa66d9ae4e8cbdb97a7d1c4346d198a5362c6d70cf771c05b29c8327f2`、[検証記録](documentation/openbsd-80-arm64-050-verification.txt)）、`netbsd-aarch64-v0.5.0`（`folimeld-0.5.0.tgz`、SHA-256: `096e0bbf07d3c76a59d1aa7b95290f512e7b55c90413b574d4b49e475cdbcc49`、[検証記録](documentation/netbsd-111-aarch64-050-verification.txt)）をビルド・公開し、全 31 言語読込・MuPDF 1.28.2・Sponsors メニュー有効化を確認。
  - 日英 README（`README_ja.md` / `README.md`）および 31 言語 GitHub Pages（`docs/`）の該当リンクと版番号を 0.5.0 へ同期。

- **0.5.0 31言語UI対応・i18n品質ゲート強化**（Android Utility `v1.2.20` / Android Viewer `v2.1.27` 最新版との翻訳パリティ達成）:
  - **UI翻訳を16言語から31言語へ拡充**（`locales/*.json`, `folimeld/i18n.py`）: タイ語（`th`）、ヒンディー語（`hi`）、ポーランド語（`pl`）、オランダ語（`nl`）、スウェーデン語（`sv`）、チェコ語（`cs`）、ハンガリー語（`hu`）、ルーマニア語（`ro`）、ギリシャ語（`el`）、デンマーク語（`da`）、ノルウェー語ブークモール（`nb`）、フィンランド語（`fi`）、トルコ語（`tr`）、ウクライナ語（`uk`）、スロバキア語（`sk`）の15言語（各190キー＋標準ダイアログボタンラベル）を新規追加。`no` / `nn` → `nb` のロケール正規化を追加。
  - **英語残存監査・31言語検証テストを追加**（`tests/test_i18n.py`, `tests/test_v040_features.py`）: 全31言語のキー網羅性、プレースホルダ一致、読込確認に加え、非英語30言語での意図しない英語残存を自動検出するテストを CI へ組み込み。

- Linux ARM64 6 ディストリ（Kali / openSUSE Leap 16.1 / openSUSE Tumbleweed / Fedora 44 / Fedora 45 / AlmaLinux 9.8）および BSD ARM64 3種（FreeBSD 15.1 aarch64 / OpenBSD 8.0 arm64 / NetBSD 11.1 aarch64）のパッケージを **0.4.0** へ更新・公開:
  - **Linux ARM64 6 ディストリ**: `kali-arm64-v0.4.0`（`folimeld_0.4.0_arm64.deb`）、`opensuse-leap161-arm64-v0.4.0`（`folimeld-0.4.0-1.lp161.aarch64.rpm`）、`opensuse-tumbleweed-arm64-v0.4.0`（`folimeld-0.4.0-1.tw20261111.aarch64.rpm`）、`fedora44-arm64-v0.4.0`（`folimeld-0.4.0-1.fc44.aarch64.rpm`）、`fedora45-arm64-v0.4.0`（`folimeld-0.4.0-1.fc45.aarch64.rpm`）、`almalinux9-arm64-v0.4.0`（`folimeld-0.4.0-1.alma9_8.aarch64.rpm`）を各 ARM64 VM 上でビルド・更新導入およびオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-distros-040-verification.txt)）。
  - **FreeBSD 15.1 aarch64 (`freebsd-aarch64-v0.4.0_1`)**: `folimeld-0.4.0_1.pkg`（SHA-256: `8a786fcdb7170078f7a58d68044c59838434f7309c5b5b8e1a6bd658132122ff`）をビルド・公開し、`pkg add -f`・全 16 言語読込・PyMuPDF 1.28.2・Sponsors メニュー有効化を確認（[検証記録](documentation/freebsd-151-aarch64-040-verification.txt)）。
  - **OpenBSD 8.0 arm64 (`openbsd-aarch64-v0.4.0`)**: `folimeld-0.4.0.tgz`（SHA-256: `e554eadb7190f78a9e3705841b12e82dbe946d6e12b9107116af03a95768f815`）および `folimeld-mupdf-1.28.2.tgz` をビルド・Signify 署名して公開し、署名検証有効での `pkg_add`・全 16 言語読込・Sponsors メニュー有効化を確認（[検証記録](documentation/openbsd-80-arm64-040-verification.txt)）。
  - **NetBSD 11.1 aarch64 (`netbsd-aarch64-v0.4.0`)**: `folimeld-0.4.0.tgz`（SHA-256: `d6d0367260685e9faaebabdc9d2c33c6b7ca1b8602b2a62a04babbc2e6cbf0f1`）をビルド・公開し、`/usr/pkg/sbin/pkg_add -u`・全 16 言語読込・Sponsors メニュー有効化を確認（[検証記録](documentation/netbsd-111-aarch64-040-verification.txt)）。
  - 日英 README（`README_ja.md` / `README.md`）および GitHub Pages（`docs/`）の該当リンクと版番号を 0.4.0 へ同期。

- Linux ARM64 向けパッケージ（Ubuntu/Debian DEB・strict Snap・Flatpak・Arch Linux ARM）を **0.4.0** へ更新・公開:
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.4.0`)**: Ubuntu 24.04 ARM64 VM 上で `folimeld_0.4.0_arm64.deb`（SHA-256: `4e77cfc05abc969af9791ff00daeee12d73802580399c83b4838a56ef585adf8`）をビルド・公開し、`dpkg -i` 導入とオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-040-verification.txt)）。
  - **Ubuntu 24.04.5 strict Snap ARM64 (`linux-snap-arm64-v0.4.0`)**: core24 strict confinement（`network` plug を含む）の `folimeld_0.4.0_arm64.snap`（SHA-256: `ce9046085e19d5fbd3c2b4d0bb21a3b6231ab9ebf30d6151997b6c2be24d7041`）をビルド・公開し、展開バイナリのオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-040-verification.txt)）。
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.4.0`)**: Freedesktop 25.08 / Python 3.13 / aarch64 上で `folimeld_0.4.0_arm64.flatpak`（SHA-256: `42ab25f15887dcbc2df90272a6cce29ae8f74db3d5cccec12cd15b7d50210644`）をビルド・公開し、サンドボックス内での全 16 言語読込・8 ページ PDF 回転／AES-256 暗号化保存再読込・画像 PDF 化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-flatpak-arm64-040-verification.txt)）。
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.4.0`)**: Arch Linux ARM aarch64（Python 3.14.10 / PyMuPDF 2.2）で `folimeld-0.4.0-1-any.pkg.tar.xz`（SHA-256: `4f9b8aea957fcc7770840846fa474625447ac52ce3cd1988e82e03824d3eb837`）をビルド・公開し、`pacman -U` 導入と全 16 言語読込・PDF 処理・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-arch-aarch64-040-verification.txt)）。
  - 日英 README（`README_ja.md` / `README.md`）および GitHub Pages（`docs/ubuntu/`・`docs/debian/`）を 0.4.0 へ同期。

- macOS Homebrew パッケージを **0.4.0** へ更新・公開:
  - **macOS Homebrew (`macos-source-v0.4.0`)**: `folimeld-0.4.0-source.tar.gz`（SHA-256: `abeab87b77ae1c1484d663f3631a196b121d2fab06a5058be417aa8dd91c1def`）を公開し、`tyamada/homebrew-tap` の `Formula/folimeld.rb`（`5e876ed`）を 0.4.0 へ更新。`brew install --build-from-source`、`brew test`、`pip check`、および `homebrew` 配布識別子での全 16 言語読込・Sponsors メニュー有効化を検証（[検証記録](documentation/macos-homebrew-040-verification.txt)）。日英 README および GitHub Pages（`docs/macos/`）を同期。

- **0.4.0 機能強化・16言語対応**（iOS Utility / Android Utility との機能・翻訳統一）:
  - **PDFページ編集機能の追加**（`folimeld/model.py`, `folimeld/dialogs.py`, `folimeld/app.py`）: 見開きページの中央2分割（垂直・水平、RTL右開き順対応）、余白の均等トリミング（1〜40%クランプ・最小サイズ境界保護付き）、選択ページの複製（`Ctrl+D`）、選択反転（`Ctrl+Shift+A`）、選択ページのみの別PDF書き出し（`Ctrl+Shift+E`）、保存時の `.pdf` 拡張子重複防止。すべて Undo/Redo に対応。
  - **ページ拡大プレビュー**（`folimeld/preview_dialog.py`）: サムネイルのダブルクリックまたは `Space` キーで起動。1〜5倍ズーム、ドラッグパン、前後ページ移動、RTL右開き操作に対応。
  - **ヘルプ・診断・サンプルPDF改善**: ヘルプ画面（`folimeld/help_dialog.py`）へ公式 YouTube 動画ガイド（日本語・英語）を追加。端末内診断ログの閲覧・コピー画面（`folimeld/diagnostics.py` / `DiagnosticsDialog`、自動送信なし）を追加。サンプルPDFダイアログで話数並び順設定（最新話から／1話から）を永続化。
  - **UI翻訳を9言語から16言語へ拡充**（`locales/*.json`, `folimeld/i18n.py`）: イタリア語（`it`）、ベトナム語（`vi`）、インドネシア語（`id`）、フィリピン語（`fil`）、ネパール語（`ne`）、繁体字中国語・香港（`zh_HK`）、マレー語（`ms`）を新規追加し、`tl`→`fil` / `in`→`id` / `zh-HK`→`zh_HK` の自動判定を実装。

- macOS Homebrew、Linux ARM64（DEB / Flatpak / Arch Linux ARM）、および BSD ARM64 3種（FreeBSD 15.1 aarch64 / OpenBSD 8.0 arm64 / NetBSD 11.1 aarch64）のパッケージを **0.3.11** へ更新・公開:
  - **macOS Homebrew (`macos-source-v0.3.11`)**: `folimeld-0.3.11-source.tar.gz`（SHA-256: `82758338b774f596a1bd66cd2809a6e4854cc97ff99985ed9416d4a8a4e8deea`）を公開し、`tyamada/homebrew-tap` の `Formula/folimeld.rb`（`bb311c2`）を 0.3.11 へ更新。`brew install --build-from-source`、`brew test`、`pip check`、および `homebrew` 配布識別子での Sponsors メニュー有効化を検証（[検証記録](documentation/macos-homebrew-0311-verification.txt)）。
  - **Ubuntu / Debian ARM64 DEB (`linux-deb-arm64-v0.3.11`)**: Ubuntu 24.04 ARM64 VM 上で `folimeld_0.3.11_arm64.deb`（SHA-256: `593faac1dc68c112d841ac75882c0e6ae15094496b1799eeebd962eeba2efd09`）をビルド・公開し、`dpkg -i` 導入とオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-0311-verification.txt)）。
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.3.11`)**: Freedesktop 25.08 / Python 3.13 / aarch64 上で `folimeld_0.3.11_arm64.flatpak`（SHA-256: `460eaa74af841fe40fe07c6df931beb623cf81bbefd808c47d38598a675985ed`）をビルド・公開し、サンドボックス内での全 9 言語読込・8 ページ PDF 回転／AES-256 暗号化保存再読込・画像 PDF 化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-flatpak-arm64-0311-verification.txt)）。
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.3.11`)**: Arch Linux ARM aarch64（Python 3.14.10 / PyMuPDF 2.1）で `folimeld-0.3.11-1-any.pkg.tar.xz`（SHA-256: `0ac75c4438890517f96ae2508a18c9f4157b9a093d6af06dc0d1cd42928f95c3`）をビルド・公開し、`pacman -U` 導入と全 9 言語読込・PDF 処理・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-arch-aarch64-0311-verification.txt)）。
  - **FreeBSD 15.1 aarch64 (`freebsd-aarch64-v0.3.11_1`)**: `folimeld-0.3.11_1.pkg`（SHA-256: `d73e3da86d8d9f15b195bc41a013651cfbc4fc8fbe9fcaaee210595b57d2732b`）をビルド・公開し、`pkg add -f`・オフスクリーン起動・PyMuPDF 1.28.2・Sponsors メニュー有効化を確認（[検証記録](documentation/freebsd-151-aarch64-0311-verification.txt)）。
  - **OpenBSD 8.0 arm64 (`openbsd-aarch64-v0.3.11`)**: `folimeld-0.3.11.tgz`（SHA-256: `65029e2981f8a8bae9874bd5b0f7e713e1af7ca7d8bdae0b2afbeb1ecd10402c`）および `folimeld-mupdf-1.28.2.tgz` をビルド・Signify 署名して公開し、署名検証有効での `pkg_add`・オフスクリーン起動・Sponsors メニュー有効化を確認（[検証記録](documentation/openbsd-80-arm64-0311-verification.txt)）。
  - **NetBSD 11.1 aarch64 (`netbsd-aarch64-v0.3.11`)**: `folimeld-0.3.11.tgz`（SHA-256: `918495b876a5f270ad52092456c336ad4da205c094d65000c24949c7489b4469`）をビルド・公開し、`/usr/pkg/sbin/pkg_add -u`・オフスクリーン起動・Sponsors メニュー有効化を確認（[検証記録](documentation/netbsd-111-aarch64-0311-verification.txt)）。
  - 日英 README（`README_ja.md` / `README.md`）および GitHub Pages（`docs/`）の該当リンクと版番号を 0.3.11 へ同期。

- Linux ARM64 向けの Flatpak および Arch Linux ARM 0.3.10 試験配布パッケージを公開:
  - **Flatpak ARM64 (`linux-flatpak-arm64-v0.3.10`)**: Ubuntu 24.04 ARM64 VM（Freedesktop 25.08 / Python 3.13 / aarch64）上で `folimeld_0.3.10_arm64.flatpak`（SHA-256: `052eb92a18e1274aac32c770a7f74474271e3936cc69f3e075282bedef8a0cf9`）をビルド・導入し、サンドボックス内（`QT_QPA_PLATFORM=offscreen`）での起動・全 9 言語読込・8 ページ PDF 回転／AES-256 暗号化保存再読込・画像 PDF 化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-flatpak-arm64-0310-verification.txt)）。
  - **Arch Linux ARM aarch64 (`linux-arch-aarch64-v0.3.10`)**: Arch Linux ARM aarch64 環境（Python 3.14.10 / PyMuPDF 2.1）で `folimeld-0.3.10-1-any.pkg.tar.xz`（SHA-256: `6db1ca127c4034e931d154b92144f185dc3f4634676fbafaa5c9ffc0e6907e66`）をビルド・`pacman -U` 導入し、全 9 言語読込・8 ページ PDF 回転／AES-256 暗号化保存再読込・画像 PDF 化・Sponsors メニュー有効化を確認（[検証記録](documentation/linux-arch-aarch64-0310-verification.txt)）。
  - 日英 README（`README_ja.md` / `README.md`）のダウンロード表へ両リリースを追加。

- 韓国・台湾・香港・マカオ展開に向けた多言語対応を強化: 繁体字中国語ロケール（`locales/zh_TW.json` / `繁體中文`）を新規追加し、`folimeld/i18n.py` で `zh_TW` / `zh_HK` / `zh_MO` / `zh_Hant` を繁体字へ自動判定するよう改善。韓国語（`locales/ko.json`）および簡体字中国語（`locales/zh.json`）の未翻訳 37 キー（パスワード・サンプル PDF 関連）を `MihirakiPDFUtility_Android` / `MihirakiPDFViewer_Android` と用語統一して補完し、単体テスト（`tests/test_i18n.py`）およびプライバシーポリシー（`docs/privacy/index.html` の `#ko` / `#zh-Hant`）を追加。

- Microsoft Store（MSIX）版限定の更新確認機能（`folimeld/store_update.py`）を追加: 起動時に Windows 標準の `StoreContext.get_app_and_optional_store_package_updates_async()` で Microsoft Store の更新版有無を確認し、更新版がある場合のみステータスバー右端へ「更新する」ボタンを表示してクリック時に Microsoft Store の商品ページ（`ms-windows-store://pdp/?ProductId=9P5X2JFZRJC3`）を開くよう実装。全 8 言語の文言・単体テスト（`tests/test_store_update.py`）・プライバシーポリシー（`docs/privacy/index.html`）を更新。

- Microsoft Store（MSIX）版限定の1回限りアプリ内購入「Folimeld サポーターバッジ」を 3 ティア構成（Bronze `folimeld.supporter.bronze` \$1.99 / ¥200、Silver `folimeld.supporter.silver` \$4.99 / ¥500、Gold `folimeld.supporter.gold` \$9.99 / ¥1,000、いずれも Durable / 永続）へ拡張し、最上位所有ティアに応じたランク別カラーのステータスバー常設バッジ・バージョン情報（About）ダイアログ表示・ヘルプメニュー表示を実装。全 8 言語の文言（`locales/*.json`）・単体テスト（`tests/test_store_support.py`）・日英仕様書（`documentation/windows-store-purchases_ja.md` / `windows-store-purchases.md`）を同期。

- macOS Homebrew、ARM64 BSD 3種（FreeBSD 15.1 aarch64 / NetBSD 11.1 aarch64 / OpenBSD 8.0 arm64）、および Ubuntu / Debian ARM64（DEB / strict Snap）のパッケージを 0.3.7 ベースへ更新・公開:
  - **macOS Homebrew (`macos-source-v0.3.7`)**: `folimeld-0.3.7-source.tar.gz` を公開し、`tyamada/homebrew-tap` の `Formula/folimeld.rb` を 0.3.7 へ更新。`brew install --build-from-source`、`brew test`、`pip check`、および `distribution="homebrew"` での Sponsors メニュー有効化を検証（[検証記録](documentation/macos-homebrew-037-verification.txt)）。
  - **FreeBSD 15.1 aarch64 (`freebsd-aarch64-v0.3.7_1`)**: `folimeld-0.3.7_1.pkg` をビルド・公開し、`pkg add -f`・オフスクリーン起動・PyMuPDF 1.28.2・Sponsors メニュー有効化を確認（[検証記録](documentation/freebsd-151-aarch64-037-verification.txt)）。
  - **OpenBSD 8.0 arm64 (`openbsd-aarch64-v0.3.7`)**: `folimeld-0.3.7.tgz` および `folimeld-mupdf-1.28.2.tgz` をビルド・Signify 署名して公開し、署名検証有効での `pkg_add`・オフスクリーン起動・Sponsors メニュー有効化を確認（[検証記録](documentation/openbsd-80-arm64-037-verification.txt)）。
  - **NetBSD 11.1 aarch64 (`netbsd-aarch64-v0.3.7`)**: `folimeld-0.3.7.tgz` をビルド・公開し、`/usr/pkg/sbin/pkg_add -u`・オフスクリーン起動・Sponsors メニュー有効化を確認（[検証記録](documentation/netbsd-111-aarch64-037-verification.txt)）。
  - **Ubuntu / Debian ARM64 (`linux-deb-arm64-v0.3.7` / `linux-snap-arm64-v0.3.7`)**: Ubuntu 24.04 ARM64 VM 上で `folimeld_0.3.7_arm64.deb` および `folimeld_0.3.7_arm64.snap` をビルド・公開し、DEB 導入とオフスクリーン起動を確認（[検証記録](documentation/linux-arm64-037-verification.txt)）。
  - 日英 README（`README_ja.md` / `README.md`）および GitHub Pages（`docs/`）の該当リンクと版番号を 0.3.7 へ同期。

- Windows 11 ARM64（Surface Pro 11等のCopilot+ PC / Snapdragon X Elite）向けに、Folimeld 0.3.7（Desktop版 0.3.7.0）の3つのプレビューパッケージをGitHub Releasesに公開:
  - **ソース＋uv版（0.3.7）**: `windows-uv-arm64-v0.3.7-preview.1`（`Folimeld-0.3.7-windows-arm64-uv-source-bc5c14d-candidate1.zip`、SHA-256: `59CEA1C9B1BAD141B706EDBC4333558DD52DDBEB658D15D1A19DEE00C5CE5CC3`）。PSF公式署名済み CPython 3.12.10 ARM64 と uv 0.13.8 aarch64 を自動取得・検証し、Smart App Control（SAC）環境下でも安全に動作。
  - **uv tool install版（0.3.7）**: `windows-uv-tool-arm64-v0.3.7-preview.1`（Pure Python Wheel `folimeld-0.3.7-py3-none-any.whl`、SHA-256: `6404BD488860565051D6D8596934EDBAC8C07B746845D05E29C16D41D912726B`）。CPython 3.12.x 隔離ツール環境で固定依存14件（`requirements-windows-arm64-uv.lock`）と共に導入・実行。
  - **Desktopインストーラー版（0.3.7.0）**: `windows-desktop-arm64-v0.3.7.0-preview.1`（`Folimeld-Desktop-0.3.7.0-arm64-setup.exe`、約37.8 MB、SHA-256: `EA58DB0103BBCF94E9118B45914F3E6292EEA03E08FAFC254DDDFA258DFCCC36`）。Python・uv事前導入不要のARM64ネイティブ（PE Machine `0xAA64`、ARM64 CRT 14.52.37029.0）ユーザー単位インストーラー。
  - 日英README、ダウンロード案内、GitHub Pages（`docs/windows/`）、内部台帳、SHA-256一覧、コミット対応記録を同期。

- Microsoft Store 次期リリース（Submission 3 / パッケージ版 1.0.4.0、アプリ版 0.3.7）に向けて、x64 および ARM64 実機環境にて Store 向けネイティブ MSIX パッケージ（`Folimeld_1.0.4.0_x64.msix`、`Folimeld_1.0.4.0_arm64.msix`）をビルドし、静的検査（`msix_preflight` 合格）およびソースバンドル関連付けを完了。公開計画書（`windows-store-release-plan_ja.md`）および受入試験表（`windows-store-acceptance_ja.md`）へ両パッケージのハッシュを記録し、日英スクリーンショットおよびプライバシーポリシー（`docs/privacy/index.html`）を更新して、2026年11月22日に Partner Center（Submission 3）へ認定審査提出を完了。

- FreeBSD 15.1、NetBSD 11.1、OpenBSD 8.0 の amd64 版 0.3.5 パッケージを公開: それぞれ `folimeld-0.3.5_1.pkg`（FreeBSD 15.1 amd64）、`folimeld-0.3.5.tgz`（NetBSD 11.1 amd64）、`folimeld-0.3.5.tgz` および `folimeld-mupdf-1.28.2.tgz`（OpenBSD 8.0 amd64、Signify署名付き）の各配布Releaseを公開し、日英のインストール手順書（`documentation/freebsd-install*.md`、`netbsd-install*.md`、`openbsd-install*.md`）およびREADMEのダウンロード表を更新・同期。

- Ubuntu amd64 strict Snap 0.3.5 パッケージを公開: Ubuntu 24.04.5 LTS amd64 環境にて core24 ベースの `folimeld_0.3.5_amd64.snap`（SHA-256: `ff71a176dba771542998b5bf48f7d89e9d118f34c937c620de897af0e4dc4570`）をビルドし、`snap install --dangerous` による更新導入、各種インターフェース接続（GNOME 拡張、Wayland、X11、OpenGL、Home 等）およびオフスクリーン GUI 起動を確認。日英の検証文書（`documentation/linux-snap-amd64-035-validation_ja.md`、`linux-snap-amd64-035-validation.md`）と検証レコードを整備。

- READMEのダウンロード一覧表から旧版となったUbuntuおよびDebian 0.3.4の記載を整理し、最新の0.3.5配布行へ一本化。

- macOS Homebrew版を 0.3.5 に更新: Python 3.14環境、ランチャー `launch_homebrew.py` を経由した配布元識別子（`homebrew`）の伝達と「ヘルプ → 開発を応援する…」メニューの有効化、5.7 MBの軽量ソースアーカイブ生成、`brew install --build-from-source tyamada/tap/folimeld` および `brew test tyamada/tap/folimeld` による動作確認・アンインストール検証を完了。

- FreeBSD 15.1 aarch64版パッケージを 0.3.5_1 に更新: ARM64向けビルドツール修正、`folimeld-0.3.5_1.pkg` ビルド、`pkg add` による導入、オフスクリーン実行および「開発を応援する…」アクションの動作確認を完了。

- OpenBSD 8.0 arm64版パッケージを 0.3.5 に更新: ARM64向けビルドツール（`tools/build_openbsd_package.py`）両対応化、Python 3.14 / LLVM 22 ベースでの `folimeld-0.3.5.tgz` ビルド、Signify による署名付与（埋め込み署名および `SHA256.sig`）、`pkg_add` による導入、オフスクリーン実行および「開発を応援する…」アクションの動作確認を完了。

- NetBSD 11.1 aarch64版パッケージを 0.3.5 に更新: ARM64向けビルドツール（`tools/build_netbsd_package.py`）両対応化、Python 3.12 / Qt6 / PySide6 6.11.2 ベースでの `folimeld-0.3.5.tgz` ビルド、`/usr/pkg/sbin/pkg_add` による導入、オフスクリーン実行および「開発を応援する…」アクションの動作確認を完了。

- Ubuntu / Debian / Kali Linux 0.3.5 パッケージの整備: 検証済み 0.3.5 DEB（amd64 / arm64）および strict Snap（arm64）のリリースステージングを準備。

- Debian、Ubuntu、およびBSD（FreeBSD、NetBSD、OpenBSD）の各パッケージをFolimeld 0.3.5ベースへ更新する計画を策定・遂行。決定論的ソースコードスナップショットZIP（`Folimeld-source-e550bf65ec95b968ddce59592f3ef4fd9e297a88b9e2b7364413592244a14e8a.zip`）の確定と関連付け、FreeBSD（`0.3.5_1`）・NetBSD（`0.3.5`）・OpenBSD（`0.3.5`）のバージョン解決および依存ソース整合性テスト（`tests/test_bsd_packages.py`、`tests/test_freebsd_package.py`）を追加して全件パスを確認。
  - **Linux (amd64)**: WSL2環境にてUbuntu 24.04 amd64 DEBパッケージ（`folimeld_0.3.5_amd64.deb`、SHA-256: `5b64a696b69cdb7c9fada6e13cd100dd35d76470ecad1408800ee558c4362174`）をビルドし、Ubuntu 24.04.4/24.04.5 LTS および Debian 13.6/13.7（Trixie）環境下にてoffscreen GUI初期化・PyMuPDF読み込み・実行ファイルの整合性を検証。READMEのダウンロード表を最新ポイントリリース（Ubuntu 24.04.5 / Debian 13.7）表記へ更新・同期。
  - **FreeBSD 15.1 (amd64)**: VirtualBox VM環境にて `folimeld-0.3.5_1.pkg`（SHA-256: `16d3d1801acae0f62bf99d89d53f8a679593e5896d1db60d46cc5b57c15946ae`）をビルドし、`pkg add -f` による更新インストールおよびoffscreen起動を検証。
  - **NetBSD 11.1 (amd64)**: VirtualBox VM環境にて `folimeld-0.3.5.tgz`（SHA-256: `7dc5c7d68e41b5120a9345fd679e5c99d46fcd7b7b50cf4f49e22d55ffec6e6a`）をビルドし、`pkg_add -u` による更新インストールおよびoffscreen起動を検証。
  - **OpenBSD 8.0 (amd64)**: VirtualBox VM環境にて ports ビルドにより `folimeld-0.3.5.tgz`（SHA-256: `6d0b68373f380622dc1bbbe4bad4d132648f8974fa7246ca9af0c22db9028e63`）および専用依存 `folimeld-mupdf-1.28.2.tgz`（SHA-256: `1d537907faf92f11f2f701f967486c03643097e8dd5dff9199e6c6a6aa87bf8c`）を生成。`pkg_sign` および `signify` による署名（`SHA256SUMS.txt.sig`）を完了し、署名検証を伴う `pkg_add -r` 更新およびoffscreen起動を検証。
  - 日英の更新・ビルド手順書（`documentation/bsd-035-release-plan_ja.md`、`bsd-035-release-plan.md`）へ確定パッケージ情報と受入結果を記録。

- Microsoft Store次期リリース（Submission 2 / パッケージ版 1.0.2.0）に向けて、Windows 11 ARM64ネイティブ対応の追加計画、PyInstaller spec（`Folimeld.spec`）のUPX無効化、日英のストア掲載文（新機能欄）および公開計画文書を整備。x64 および ARM64 実機環境にてStore向けネイティブMSIXパッケージ（`Folimeld_1.0.2.0_x64.msix`、`Folimeld_1.0.2.0_arm64.msix`）をビルドし、静的検査（`msix_preflight` 合格）およびソースバンドル関連付けを完了して公開計画書（`windows-store-release-plan_ja.md`）および受入試験表（`windows-store-acceptance_ja.md`）へ確定パッケージ情報を記録。2026年11月16日にPartner Center（Submission 2）へ審査提出を完了。無料アプリのみとして応援購入（アドオン）は無効を維持。

- Windows 11向けの3つのプレビューパッケージ（ソース＋uv版、`uv tool install`版、Desktopインストーラー版）について、x86_64とARM64共通の事前準備・ダウンロード・インストール・実行手順を統合・整理し、各アーキテクチャ別のハッシュ照合・Smart App Control対応案内を日英READMEおよびドキュメントに拡充。

- Windows 11 ARM64（Surface Pro 11等のCopilot+ PC / Snapdragon X Elite）向けに3つの試験公開パッケージ（ソース＋uv版、`uv tool install`版、PyInstaller onedir＋Inno Setup Desktopインストーラー版）を追加。
  - Python Software Foundation（PSF）公式署名済み CPython 3.12.10 ARM64（`pythonarm64.3.12.10.nupkg`）およびARM64ネイティブ uv 0.13.8 を採用し、Windows 11 の Smart App Control（スマート アプリ コントロール: SAC）有効環境下で未署名バイナリのロードブロック通知を抑止・防止する構成を確立。
  - `install_uv.ps1`、`launch_uv.py`、`folimeld.uv_tool_launcher`、`folimeld.desktop_profile`、`folimeld.uv_tool_profile`、`pyproject.toml`、`Folimeld-desktop.spec`、`tools.desktop_build`、`tools.desktop_compile`、`tools.uv_tool_build` をARM64ネイティブ（PE Machine `0xAA64`、ARM64 CRT 14.52.37029.0）へ両対応化。
  - 単体テストスイートを拡充し、ARM64プロファイル受容・未署名WebPのSAC環境下スキップ安全処理を検証。

- Windows 11 x86_64向けの`uv tool install`版（Pure Python Wheel / GitHub Releases配布）を追加。`pyproject.toml`、決定論的Wheel・対応ソースZIP生成と整合検査ツール（`tools.uv_tool_build`）、パッケージ内`_resources`解決（`folimeld.resources`）、専用プロファイル（`%LOCALAPPDATA%\Folimeld-UV-Tool`）、`Local\Folimeld-UV-Tool` MutexとCPython 3.12.xマイナー一致＋固定依存14件を検証する専用ランチャー（`folimeld` / `folimeld-console`）、日英手順書と単体テストを整備し、隔離環境での`uv tool install`導入と起動を確認。

- Linux ARM64 strict Snap 0.3.4+fix1試験版を公開。固有の画像変換/保存/終了、同一候補再導入、制限状態、外側ライブラリの対応資料を確認。自動更新によるXorg中断を別記し、更新後の再試験に成功。

- Linux ARM64 DEB 0.3.4+fix1修正試験版を公開。画像変換後の終了クラッシュ修正、再ビルドのバイト一致、Ubuntu ARM64の実画面/削除再導入、210ネイティブ実体の対応ソースを検証。Debianの受入は保存済み同一DEB記録で、今回未再試験。既存配布物を保持。

- Linux向けRPMビルド（Fedora・Leap16.1・Tumbleweed・AlmaLinux9）、既存パッケージの上書き拒否、非同期サムネイル回転の表示修正、PyInstaller全文・LibTIFF LZW告知をmainへ統合。ソース版を0.3.5へ同期（既存の他OS配布物は変更せず）。
- 公開済みDEB 0.3.5をUbuntu24.04.4で追加検証し、Mozc変換、GIO、暗号化PDFの編集保存・再認証、画像取込保存を確認。Debian/Kaliの追加機能は未再試験。

- OpenBSD 8.0 / amd64向けに本体・専用MuPDF依存の署名付きパッケージ、対応ソース、ビルド工具と日英インストール手順を追加

- WindowsビルドのDLL検索パスをPython・Windows・Gitの必要な場所に限定し、無関係なツール由来のDLL混入を防止。ネイティブバイナリの収集元を検査し、想定外の場所ならビルドを停止
- Windows実行ファイルにPer-Monitor V2のDPI対応マニフェストを追加。後続の実機試験でもWACKのDPI警告が残り、原因を継続調査
- 日英のStore掲載文下書き・スクリーンショット計画・公開情報確認表と、試験用Dynabook到着後の手順・結果記録テンプレートを追加
- 対応ソース・実行ファイルのハッシュを照合した短期署名の開発用MSIX試験一式と、別PCでの導入・記録・範囲を限定した後始末スクリプトを追加
- Windows x64の暗号化依存についてチェックサム照合済みのOpenSSL・Rustソースとネイティブ依存の告知を収集し、再収集ツール・整合性テスト・調査記録を追加
- 画像変換の中間PDFを直接暗号化して書き出し、認証後にメモリから開くよう変更。認証・変換失敗時の編集中文書の保持と一時ファイルの削除を検証
- 履歴退避と保存用の一時入力をAES-256-GCMで暗号化し、鍵をファイルや設定へ保存せず、認証完了後のみPDF処理へ渡すよう変更。改ざん・短い書き込み・異常終了・保存失敗時の復旧を検証し、暗号化メタデータを含む履歴容量計算と依存ライブラリの告知を更新
- Microsoftへの移行問い合わせの回答待ちに進める作業として、実装に基づく日英のプライバシーポリシー下書きと公開前の一時データ・ログ確認項目を追加
- Microsoft Store公開方針をMSIX方式として記録し、開発/Storeビルドの分離、提出版番号とIdentityの事前検証、生成MSIXの静的検査を追加。既存EXE/MSI登録からの移行・名前の扱いと実Identityの取得は確認待ち
- 補助文書・検証記録・README用画像を `docs/` から `documentation/` へ移動し、文書リンクと配布用ソースZIPの収集処理を更新
- ドキュメントのファイル名を英語版は `ベース名.md`、日本語版は `ベース名_ja.md` に統一し、文書間のリンクと翻訳同期ルールを更新
- PDF保存時のストリーム重複検査を省き、大きな画像PDFの保存を高速化。保存中の進捗画面と別プロセスでの書き出しを追加し、失敗時の編集内容・履歴の保持と、書き出し失敗時の既存保存先の保護を検証
- メモリ上限128 MiBを超えるUndo・Redo履歴をローカルの一時ファイルへ最大1 GiB退避し、大きな文書でも履歴を利用可能に変更。文書終了・履歴分岐時に不要な一時履歴を解放
- サムネイル管理を専用クラスへ分離し、スクロール時の表示範囲探索と連続選択ページの移動を効率化
- 配布・CI用の依存バージョン制約、未使用コード検査、モデル・履歴層の型検査、容量制限付きローカルエラーログを追加
- Windowsで画像変換プロセスが結果を返さず終了した場合のパイプ切断も検知し、待ち続ける問題を修正

- ファイルメニューに「終了」を追加。画像フォルダ選択で全種類のファイル名を表示し、Windowsでは設定済みOneDriveフォルダへのショートカットを追加

- 画像フォルダを一覧表示し、名前・作成日時・更新日時の昇順／降順で新規PDFへ一括取り込み。画像の除外、ページサイズ選択、進捗表示とキャンセルに対応

- 性能計測でUndo/Redoの実行有無を記録し、画像PDF3件の各3回の計測と3 OSのCI成功を記録
- 大きなPDFではサムネイルを表示範囲と前後に限定し、画面外の画像を解放してスクロール時に再描画。通常は最大64枚を保持し、64ページ以下の文書は全ページを保持
- 保存後、編集失敗時のロールバック後、プロパティ画面を閉じた際に、差し替えられたPDFとサムネイルを再同期
- 性能計測に全体スクロールと保持サムネイル数を追加し、1,000ページPDFで改善前後を各3回比較
- PDF操作の入力検証と編集エラー表示を強化し、失敗時の履歴・保存状態の保持を検証
- 単一ページの並べ替えを1回の移動に変更し、サムネイルの連続描画を約16msで区切る
- Windows・Linux・macOS向けのテストCI、静的チェック、PDF性能計測ツール、配布前の検証手順を追加
- 保存失敗後も編集内容とUndo・Redo履歴を保持し、再保存できるよう修正。一時ファイル名の衝突と失敗時の残留を防止
- スクロールする見開きレイアウトの表紙設定について、プロパティ画面と保存内容の不整合を修正
- サムネイルを再利用し、表示範囲を優先して少数ずつ描画。回転時は対象ページのみ再描画
- Undo・Redo履歴のPDFデータに合計128 MiBの上限を設定し、古い履歴から削除

## 0.3.7 Linux / BSD amd64 試験配布（全10ターゲット） - 2026-11-22

- 確定コミット `01501d7125419007420f2adb1cd503969684dacb`（ブランチ `release/linux-bsd-amd64-0.3.7`）を基点に、Linux / BSD amd64（x86_64）全10ターゲットを Pre-release として公開し、既存 `latest`（`macos-source-v0.3.5`）および旧 0.3.5 系・ARM64 配布物を維持。全10 Release の全42アセットを未認証 HTTPS で再取得し、サイズ・SHA-256 の一致を確認。
  - **Linux DEB / strict Snap**: [`linux-deb-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.3.7)（Ubuntu 24.04.5 / Debian 13.7 / Kali Rolling 2026.3 の各 Test WSL2 で更新導入・offscreen 起動を確認）、[`linux-snap-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-amd64-v0.3.7)（Ubuntu 24.04.5 で `snap install --dangerous`・offscreen 起動を確認）。
  - **Linux RPM**: [`opensuse-tumbleweed20261110-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed20261110-amd64-v0.3.7)、[`opensuse-leap161-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-amd64-v0.3.7)、[`fedora44-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/fedora44-amd64-v0.3.7)、[`fedora45-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/fedora45-amd64-v0.3.7)、[`almalinux9-amd64-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-amd64-v0.3.7)（各ディストリビューションの専用 Test WSL2 で導入・offscreen 起動を確認）。
  - **BSD**: [`freebsd-v0.3.7_1`](https://github.com/tyamada/Folimeld/releases/tag/freebsd-v0.3.7_1)（FreeBSD 15.1 VM で `pkg add -f`・offscreen 起動を確認）、[`netbsd-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/netbsd-v0.3.7)（NetBSD 11.1 VM で `pkg_add -u`・offscreen 起動を確認）、[`openbsd-v0.3.7`](https://github.com/tyamada/Folimeld/releases/tag/openbsd-v0.3.7)（OpenBSD 8.0 VM で Signify 署名付与・`signify -V` 検証・`pkg_add -r`・offscreen 起動を確認）。

## 0.3.7.0 Windows x64 Desktop インストーラー版プレビュー / 0.3.7 ソース＋uv版プレビュー - 2026-11-22

- 確定コミット `6841276fa3de03b039076c91cf947c8198c757df`（ブランチ `release/windows-x64-0.3.7-preview.1`）を基点に、[Windows 11 x64 Desktop インストーラー版 0.3.7.0 プレビュー](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-v0.3.7.0-preview.1)（12ファイル）および [Windows 11 x64 ソース＋uv版 0.3.7 プレビュー](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-v0.3.7-preview.1)（4ファイル）を Pre-release として公開し、既存 `latest`（`macos-source-v0.3.5`）および旧 0.3.5 系配布物を維持。公開先から未認証 HTTPS で全16ファイルを再取得し、サイズ・SHA-256の一致を確認。
- 0.3.5 以降に追加された「PDFを閉じる」操作・未読込時案内、および「ファイル → サンプルPDFを開く…」からのサンプルPDFマンガ1冊ずつのオンライン取得・SHA-256検証・作業コピー展開機能を両配布経路へ反映。
- Desktop インストーラー版 0.3.7.0 では、`Local\Folimeld-Desktop` Mutex 保持中の導入拒否（終了コード 1）、通常権限新規導入と全201ファイルの `payload-review.json` との SHA-256 一致、同一版上書き拒否（終了コード 7）、凍結 `FolimeldDesktop.exe` の起動・重複起動拒否（終了コード 1）・正常終了（終了コード 0）、`unins000.exe` による削除と設定データ保持を確認。
- ソース＋uv版 0.3.7 では、ZIP の SHA-256 照合・新規専用フォルダー展開、`install_uv.ps1` による固定環境（CPython 3.12.16・uv 0.13.8・依存14件）の導入・`uv pip check`・ショートカット生成、オンラインサンプルカタログ取得・日本語マンガ1冊のダウンロード／SHA-256検証・PDF保存再読込、`launch_uv.py` での GUI 起動とログ出力を確認。
- 3ワーカー実機 PID 観測、旧版（0.3.5 / 0.3.5.0）からの更新・復帰、本番 Store 版との併存、複数倍率・複数モニター移動、ARM64 は未確認。Store 版 1.0.1.0 への更新ではない。

## 0.3.7 preview.1 Windows x64 uv tool install 版プレビュー - 2026-11-21

- [Windows 11 x64 uv tool install版0.3.7 preview.1](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-v0.3.7-preview.1)をPre-releaseとして公開し、Latestと既存の0.3.5／0.3.6配布物を維持。Wheel、対応ソース、台帳、依存ロック、告知など全10ファイルを公開先から再取得し、サイズ・SHA-256の一致を確認。
- ファイルメニューまたはPDF未読込時の案内の「サンプルPDFを開く…」から、サンプルPDFマンガを1冊ずつ取得する機能を追加。言語フィルター（初期値はアプリ／システム言語）、最新話から（既定）／1話からの表示順、著作権・CC BY 4.0表示に対応。取得したPDFのSHA-256を検証し、別の編集用コピーを開く。PDF本体は同梱せず、初回取得には通信が必要。検証済み原本はオフラインでも再利用できる。
- 新規の隔離uv tool環境への導入、GUI起動、オンライン一覧、日本語マンガ1冊の取得・検証、8ページ表示・別名保存・再読込・終了を確認。今回の候補での3ワーカー実機PID観測、更新／旧版復帰、Store併存、複数倍率、ARM64は未確認。
- 通常利用にはMicrosoft Store版を引き続き推奨。Store版1.0.1.0にはこの取得機能は含まれず、今回の公開はStore版の更新ではない。ARM64のuv tool install版は既存0.3.5の案内を維持。

## 0.3.5.0 Windows x64 Desktop インストーラー版プレビュー - 2026-11-16

- Windows 11 x64向けの[Desktopインストーラー版プレビュー](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-v0.3.5.0-preview.1)（PyInstaller onedir + Inno Setup 7.1.1）をPre-releaseとして公開（既存latestは保持）。Setup EXE・対応ソースZIP・ペイロード台帳・内部ソース台帳・コミット対応記録・第三者告知・依存ソース台帳・CRT利用者告知（日英）・SHA-256一覧の計12ファイルを配布し、公開後の全12添付の再取得とサイズ・SHA-256一致を確認。
- Microsoft Runtime（14.44.35211.0）に限定した同意ページと原文RTFハッシュガード、不要Qtモジュール除外と正規CRT 7件統一、`Local\Folimeld-Desktop` Mutex保護、`%LOCALAPPDATA%\Folimeld-Desktop` 設定・ログ分離を検証。実機でのMutex保持中インストール拒否、通常権限インストール後の全201ファイルSHA-256一致、同一版上書き拒否、凍結`FolimeldDesktop.exe`でのPDF起動・Per-Monitor V2 DPI・重複起動拒否・正常終了、`unins000.exe`による削除と設定保持を確認。

## 0.3.5 Windows x64 uv tool install 版プレビュー - 2026-11-16

- Windows 11 x86_64向けの[uv tool install版プレビュー](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-v0.3.5-preview.1)（Pure Python Wheel / GitHub Releases配布）をPre-releaseとして公開（既存latestは保持）。Wheel・固定依存ロック・ランタイム定義・対応ソースZIP・内部台帳・コミット対応記録・第三者告知・依存ソース台帳・SHA-256一覧の計10ファイルを配布し、公開後の全10添付の再取得とサイズ・SHA-256一致を確認。
- `pyproject.toml`、決定論的Wheel・対応ソースZIP生成と整合検査ツール（`tools.uv_tool_build`）、パッケージ内`_resources`解決（`folimeld.resources`）、専用プロファイル（`%LOCALAPPDATA%\Folimeld-UV-Tool`）、`Local\Folimeld-UV-Tool` MutexとCPython 3.12.xマイナー一致＋固定依存14件を検証する専用ランチャー（`folimeld` / `folimeld-console`）を実装。隔離環境での`uv tool install`導入、実画面GUIでのPDF編集・画像変換・3ワーカー・Per-Monitor V2 DPI・再起動後の設定保持・Mutex二重起動拒否・他エディションおよびレジストリ非干渉を確認。

## 0.3.5 Windows x64 uv版プレビュー - 2026-11-15

- Windows 11 x64向けの[ソース＋uv版プレビュー](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-v0.3.5-preview.1)をPre-releaseとして公開。ソースZIP・内部台帳・コミットとの対応記録・SHA-256一覧を配布。Microsoft Store配布は引き続き標準のWindows配布経路として維持。
- CPython 3.12.16・uv 0.13.8・依存14件を固定し、設定・ログを専用保存先へ分離。公開候補ZIPからの新規導入、正規起動、PDF表示・別名保存・再読込、画像変換・保存、3ワーカーの起動終了、再起動後の設定保持を確認。公開先から取得した4ファイルのサイズ・SHA-256が一致。
- 本番Store版との併存、異なる版への更新・旧版復帰、複数倍率・モニター移動、既知クラッシュへの修正効果は未確認。

## 0.3.5 Kali ARM64試験版 - 2026-11-14

- [Kali2026.3 ARM64 DEB0.3.5](https://github.com/tyamada/Folimeld/releases/tag/kali-arm64-v0.3.5)を公開。新規ARM64環境でPDF編集/画像変換/保存、完全削除再導入と文書/設定保持、最小依存起動を確認。一般ユーザーXorg/IceWM、GUI3回終了0。
- 410tests/69subtests成功、9skip、ruff成功。1011入力・173AArch64実体・30対応ソース、全16公開後添付再取得を照合。CFFIは公式ソースと動的Kali libffiで構築し公式219tests成功。ELF/DEBとも2出力先一致。未署名GitHub試験版、glibc>=2.43。他版/current rolling/実機/完全なデスクトップ/Wayland/IME/旧版更新未検証。既存公開物/latestを保持。

## 0.3.5 openSUSE Tumbleweed ARM64試験版 - 2026-11-14

- [Tumbleweed20261111 ARM64 RPM0.3.5-1](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed-arm64-v0.3.5)を公開。一般ユーザーXorg/IceWM、SELinux EnforcingでGUI3回終了0、PDF編集/画像変換/保存、完全削除再導入と文書/設定保持、最小依存起動を確認。
- 410tests/69subtests成功、9skip、ruff成功、別出力先ELF一致。1001入力・201AArch64実体・32signed SRPM・全16公開後添付再取得を照合。未署名GitHub試験版、glibc>=2.44。別スナップショット/実機/Wayland/IME/旧版更新は未検証。最小デスクトップのCJK文字表示には追加フォントが必要。既存公開物/latestを保持。

## 0.3.5 openSUSE Leap 16.1 ARM64試験版 - 2026-11-13

- [Leap16.1 ARM64 RPM 0.3.5-1](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-arm64-v0.3.5)を公開。ARM64固有の新規導入、PDF編集/画像変換/保存、完全削除再導入と文書・設定保持、最小依存起動を確認。SELinux Enforcing、GUI3回終了0。
- 410 passed/9 skipped/69 subtests、別出力先ELF一致、999入力、202AArch64実体（公式wheel105/署名付きOS内容95/修正版Brotliソースビルド2）、対応32SRPM、全16添付の公開後再取得を照合。未署名GitHub試験版、glibc>=2.40。実機/Wayland/IME/旧版更新等は未検証。既存公開物/latestを保持。

## 0.3.5 AlmaLinux 9 ARM64試験版 - 2026-11-13

- [AlmaLinux9.8 ARM64 RPM0.3.5-2](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-arm64-v0.3.5)を公開。glibc2.34上でQt/PySide6.11.2を必要モジュールに限定してソースビルド。Qt標準翻訳カタログは含まず、アプリ独自翻訳は同梱。revision2で最小環境のOpenGL依存不足を修正。
- ARM64実行VMで編集保存・画像PDF・完全削除再導入と文書/設定保持・GUI3回正常終了、最小依存起動を検証。410 passed/9 skipped/69 subtests、994入力・163実体・39署名付きSRPM・全16公開添付の再取得を照合。同じQt SDKの2ビルド先でELF一致、RPM時刻は異なる。未署名試験配布、受入は9.8のみ。実機/Wayland/IME/旧版更新等は未検証。既存公開物/latest保持。

## 0.3.5 Fedora 45 ARM64試験版 - 2026-11-13

- [Fedora45 ARM64 RPM 0.3.5-1](https://github.com/tyamada/Folimeld/releases/tag/fedora45-arm64-v0.3.5)を公開。ARM64固有の新規導入・編集保存・画像PDF・完全削除再導入と文書/設定保持、最小依存構成起動を確認。SELinux Enforcingを維持し、GUI3回正常終了。
- Fedora ARM64テスト409 passed/9 skipped/67 subtests、同一VMの別ビルド先でELF一致、981入力と200 AArch64実体の対応、34署名付きSRPM、全16添付の公開後再取得を照合。RPMヘッダー時刻は異なる。未署名GitHub試験配布で、実機/Wayland/IME/旧版更新等は未検証。既存公開物とlatestを保持。

## 0.3.5 Fedora 44 ARM64試験版 - 2026-11-13

- [Fedora44 ARM64 RPM 0.3.5-1](https://github.com/tyamada/Folimeld/releases/tag/fedora44-arm64-v0.3.5)を公開。ARM64固有の新規導入・編集保存・画像PDF・完全削除再導入と文書/設定保持、最小依存構成起動を確認。SELinux Enforcingを維持し、GUI3回正常終了。
- Fedora ARM64テスト409 passed/9 skipped/67 subtests、同一VMの別ビルド先でELF一致、974入力と200 AArch64実体の対応、34署名付きSRPM、全16添付の公開後再取得を照合。RPMヘッダー時刻は異なる。未署名GitHub試験配布で、実機/Wayland/IME/旧版更新等は未検証。既存公開物とlatestを保持。

## 0.3.5 Linux strict Snap ARM64試験版 - 2026-11-13

- [Ubuntu24.04向けARM64 strict Snap 0.3.5](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-arm64-v0.3.5)を公開。Snap固有の編集・画像変換・保存・正常終了、旧版更新・同一候補再導入と文書/設定保持を今回確認。AppArmor enforce・Seccomp2と限定的な許可/拒否試験を記録。
- ARM64テスト409 passed/9 skipped、同一VM内の別ビルド先でSnap一致、968入力/内部210・外側11実体の対応資料、全16添付の公開後再取得照合を確認。完全削除再導入・IME/Wayland/実機等は未検証。Store署名のないGitHub配布として、既存公開物とlatestを保持。

## 0.3.5 Linux DEB ARM64試験版 - 2026-11-13

- [Ubuntu24.04／Debian13向けARM64 DEB 0.3.5](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.3.5)を公開。両OSで主要PDF編集・画像変換・正常終了・削除再導入と文書/設定保持を今回検証し、保存PDFの順序/回転/画素を照合。
- ARM64テスト409 passed/9 skipped、最小Ubuntu起動、同一VM内の別ビルド先でDEB一致、961入力/210 AArch64実体の対応資料、全16添付の公開後再ダウンロード照合を記録。IME/Wayland/実機/暗号化・フォームGUIは今回未再試験。既存公開物とlatestを保持。

## 0.3.5 Linux DEB amd64試験版 - 2026-11-13

- Ubuntu 24.04.4・Debian 13.6・Kali Rolling 2026.3の専用WSL2/WSLgで更新・削除再導入・起動と日本語PDF回転/Undoを確認した[amd64 DEB試験版](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.3.5)を公開。Ubuntuでは追加の編集・保存再読込・最小chroot起動も確認。
- ソース870入力、実ネイティブ214項目、Ubuntu対応ソース61件、署名付きSourcesインデックス53件、公開12添付を照合。IME/GIO/暗号化PDF/画像GUIの未再試験を明記し、既存0.3.4・ARM64・Snapとlatestを保持。

## 0.3.5 openSUSE Tumbleweed 20261110 amd64試験版 - 2026-11-13

- 専用WSL2/WSLgで検証した0.3.5-1.tw20261110のamd64 RPMを[GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed20261110-amd64-v0.3.5)で公開。主要GUI・日本語名保存/GIO・Mozc入力・暗号化PDF・画像PDF、更新・削除再導入・新規最小installroot起動を確認。
- 864入力を専用ソースコミットへ固定し、実配布206実体、署名検証済み35 SRPMと11添付を照合。最小rootは通常のローリングリポジトリを用いたchrootで、独立した20261110環境のブートではない。他スナップショット・通常デスクトップ・ARM64・公開0.3.4からの移行等は未検証。既存Releaseとlatestを保持。

## 0.3.5 openSUSE Leap 16.1 amd64試験版 - 2026-11-13

- 専用WSL2/WSLgで検証したamd64 RPM（0.3.5-1）を[GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-amd64-v0.3.5)で試験公開。PDF編集・日本語名保存/GIO再読込・暗号化PDF・画像PDF・Mozc日本語入力、更新・削除再導入・新規最小installroot起動を確認。
- 対応ソース858入力を専用コミットへ固定。実配布209ネイティブ実体、署名検証済み36 SRPMと11添付を照合。通常デスクトップ・ARM64・Tumbleweed・公開Ubuntu/Debian 0.3.4からの移行は対象外。合成入力での失敗と再試験・来歴上の制約を明記し、既存配布物とlatestを保持。

## 0.3.5 Fedora 44 amd64試験版 - 2026-11-13

- Fedora 44専用WSL2/WSLgで検証したamd64 RPM（0.3.5-2）を[GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/fedora44-amd64-v0.3.5)で試験公開。PDF編集・日本語名保存再読込・暗号化PDF・画像PDF・日本語入力・GIO、更新・削除再導入・新規最小installroot起動を確認。
- 対応ソース822入力、実配布207ネイティブ実体、署名検証済み37 SRPMと11添付を照合。通常デスクトップ・ARM64・公開Ubuntu/Debian 0.3.4からの移行等は未検証。既存配布物とlatestを保持。

## 0.3.5 Fedora 45 amd64試験版 - 2026-11-13

- Fedora 45のWSL2／WSLgで検証したamd64 RPM（0.3.5-2）を[GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/fedora45-amd64-v0.3.5)で試験公開（日本時間）。
- PDF編集・日本語名保存と再読込・暗号化PDF・画像PDF・日本語入力・GIO、更新・削除再導入・新規最小依存installrootでのoffscreen起動を確認。通常デスクトップ・Fedora 44・ARM64・公開Ubuntu／Debian 0.3.4からの移行は未検証。
- 対応ソース785入力を専用コミットへ固定し、依存ソース別添・第三者告知・検証記録・制限事項・SHA-256チェックサムを含む11件を添付。RPMとチェックサムは未署名。既存配布物とlatestは保持。

## 0.3.5 AlmaLinux 9 amd64試験版 - 2026-11-12

- AlmaLinux 9.8のWSL2／WSLgで検証したamd64 RPM（0.3.5-5）を[GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-amd64-v0.3.5)で試験公開。
- PDF編集・日本語名での別名保存と再読込・日本語入力、候補間の更新・削除再導入・最小依存起動を確認。通常デスクトップ・ARM64・AlmaLinux 10・公開Ubuntu／Debian 0.3.4からの移行は未検証。
- サムネイル描画修正とPyInstaller・LibTIFF LZW・ICU・Qt/MuPDFの補足告知を反映。対応ソース、依存ソース資料、検証記録、既知の制約とSHA-256チェックサムを添付。既存Ubuntu／Debian 0.3.4や他OSの配布物は保持。

## 0.3.4 - 2026-11-10

- 2026年11月10日、Folimeld 0.3.4のLinux版を公開しました。
- Ubuntu 24.04・Debian 13向けにamd64／ARM64のDEB、Ubuntu 24.04向けにamd64／ARM64のSnapを公開しました。
- 対応ソースとSHA-256チェックサムは[Linux版0.3.4のGitHub Release](https://github.com/tyamada/Folimeld/releases/tag/linux-v0.3.4)で確認できます。

## 0.3.3_1 FreeBSD ARM64版の試験公開 - 2026-11-10

- FreeBSD 15.1 ARM64（aarch64）向けにFolimeld 0.3.3のパッケージ改訂1を試験公開しました。
- MacBook Air M5上のQEMU（HVF）で、Xorgデスクトップ環境での導入と動作を確認しました。
- パッケージ、対応ソース、導入手順は[FreeBSD ARM64版のGitHub Release](https://github.com/tyamada/Folimeld/releases/tag/freebsd-aarch64-v0.3.3_1)で確認できます。

## 1.0.1.0 - 2026-11-09

- 2026年11月9日、Folimeld 1.0.1.0（Windows 11 x64）を日本と米国のMicrosoft Storeで無料公開しました。 [日本のMicrosoft Store](https://apps.microsoft.com/detail/9P5X2JFZRJC3?hl=ja-JP&gl=JP) · [米国のMicrosoft Store](https://apps.microsoft.com/detail/9P5X2JFZRJC3?hl=en-US&gl=US)

## 0.3.3 - 2026-09-09

- 配布用debをUbuntu 22.04でビルドし、Ubuntu 22.04以降に対応。X11依存ライブラリの指定も補完
- ライセンス全文と第三者の告知をバージョン情報から専用画面へ移動し、ヘルプメニューに「ライセンス」を追加
- ARM64環境でWindows EXE / MSIX、Linux deb / Snapのビルドを検証
- Linux用スクリプトの改行、Snapの出力先、Debian最小構成でのフォント設定依存を修正
- ビルド時のソース保存と配布物の対応記録を追加し、ソースZIP名の記録を修正

## 0.3.2 - 2026-09-07

- 通常起動時、WinRTなどのパッケージ情報がなくてもバージョン情報を表示できるよう修正
- バージョン情報に著作権、ライセンス全文、第三者の告知、ソースコードへのリンクを追加
- 各OSのビルドにライセンス文書と依存パッケージの告知を同梱

## 0.3.1 - 2026-09-06

- 表紙のチェック状態に応じてページ表示の説明とレイアウト変更案内を即時更新
- 文書のプロパティの詳細に「ページを表示」を追加し、選択中のページレイアウトの説明をリアルタイムに表示
- ページ表示の説明を上端揃えに変更し、表紙選択時の翻訳エラーを修正

## 0.3.0 - 2026-09-04

- プロジェクトのライセンスをGNU Affero General Public License v3.0へ変更
- アプリのバージョンを一元管理し、各配布形式のメタデータへ自動反映
- Folimeldの新しいアプリアイコンと、各OS・Microsoft Store向け画像を追加
- PDFファイルの関連付けをMSIXマニフェストへ移行
- Microsoft Store向けx64 MSIXのビルドに対応
- ARM64 MSIXのビルド手順と、アーキテクチャ誤指定の検出を追加
- READMEをGitHub公開向けに再構成し、開発手順と変更履歴を別文書へ分離

## 0.2.5 - 2026-09-03

- スクロール動作を改善

## 0.2.4 - 2026-08-31

- Ubuntuに対応

## 0.2.3 - 2026-08-31

- PDFバージョンの自動変更に対応

## 0.2.2 - 2026-08-30

- macOS向けビルド手順、アイコン、署名を整備

## 0.2.1 - 2026-08-30

- macOS上でWindows依存処理を安全に無効化

## 0.2.0 - 2026-08-30

- アプリ名をFolimeldへ変更

## 0.1.0 - 2026-08-29

- 最初のリリース
