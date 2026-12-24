# Folimeld

公開状況・X案内の確認結果（2026-11-23）は[公開準備記録](documentation/publication-status-20261123_ja.md)を参照してください。既存の保留事項は維持しています。

[English](README.md) | [日本語](README_ja.md)

[ホームページ](https://tyamada.github.io/Folimeld/index_ja.html)

漫画サンプルPDFは[サンプルPDF集約ページ](https://tyamada.github.io/manga-prompt-kit/samples/ja/)から話数・言語を選んで取得できます。作者：こまいろ日和 / Komairo Hiyori、CC BY 4.0。PDFの配布先は集約ページの固定GitHub Releaseであり、このリポジトリではありません。

![Folimeld icon](assets/Folimeld.iconset/icon_128x128.png)

Folimeld は、PDF のページを見ながら並べ替え、回転、挿入、削除できるデスクトップアプリです。Windows、macOS、Ubuntu、Debianで利用でき、openSUSE・Fedora・AlmaLinux・FreeBSD・NetBSD・OpenBSD向けにも試験配布しています。編集するファイルを外部サービスへ送信せず、ローカル環境で処理します。

![Folimeld main window](documentation/screenshots/main-window-macos_ja.png)

### 画像フォルダからPDFを作成

「ファイル → 画像フォルダからPDFを作成…」でフォルダ直下のJPEG・PNG・BMP・TIFF・WebPを一覧表示し、名前・作成日時・更新日時の昇順／降順を選択できます。初期値は名前の自然順・昇順です。不要な画像は除外できます。「読み込み」を押すまで画像のデコードは行いません。1画像を1ページ（複数ページTIFFは各フレームを1ページ）に変換し、新規の未保存PDFとして編集・保存できます。ページサイズは画像に合わせるかA4を選択できます。画像の向きを反映し、透明部分は白背景にします。画像サイズはDPI（不明・異常時は300 DPI）から決定します。サブフォルダとアニメーションWebPは対象外です。作成日時を取得できない画像は末尾に配置し、同一日時は名前の昇順です。変換はキャンセルでき、失敗時は現在の文書を保持します。


「ファイル → 終了」でアプリを終了できます。未保存の変更があれば保存を確認します。Windows版の画像フォルダ選択画面では、設定済みの個人用・職場用OneDriveフォルダを左側のショートカットから選択できます。最初のフォルダ選択画面でもすべての種類のファイル名を表示し、選択対象はフォルダに限定します。

## 特長

- 編集メニューまたはツールバーから複数回のUndo（元に戻す）・Redo（やり直す）。ページ操作、プロパティ、閲覧パスワードの変更に対応。保存後も履歴を保持し、別のPDFを開くとリセットします。Undo・Redo履歴のPDFデータは合計128 MiBまでメモリに保持し、超過分は合計1 GiBまでローカルの一時ファイルへ退避します。両方の上限を超えた場合や退避に失敗した場合は古い履歴から削除し、1件がディスク上限を超える場合は保持しません。一時履歴は文書を閉じる際に解放します。編集・保存中の一時データやサムネイルはこの上限に含まれず、文書全体の一時的なメモリ使用量は増える場合があります。
- 保存中は進捗画面を表示し、PDFの圧縮・書き出しを別プロセスで処理します。保存中の編集とキャンセルはできません。別プロセスへ渡す文書の準備と保存完了時の文書切替は同期処理です。
- 履歴の退避、保存処理の一時入力、画像変換中の一時PDFは暗号化し、鍵はファイルや設定へ保存しません。利用者が指定する保存先PDFには、選択したパスワード設定を適用します。
- サムネイルを見ながらPDFページを並べ替え、ダブルクリックまたはメニューから1x〜5xズーム可能なページプレビューを表示
- 複数ページをまとめて選択・選択反転・移動・回転・複製・削除・選択ページのみ書き出し
- 見開きページの左右／上下スマート分割、および余白のパーセント指定トリミング
- 別のPDFや、同じサイズの空白ページを挿入
- PDFバージョン、ページレイアウト、綴じ方向を編集
- 閲覧パスワードの設定と解除
- 診断ログビューア（ヘルプメニューから最新ログの閲覧・コピー・ログフォルダを開く）と公式動画ガイドへのリンク
- 75言語のUIに対応（日本語・英語・中国語・韓国語・欧州言語・東南アジア／南アジア言語・中央アジア／コーカサス／アフリカ言語・アラビア語／ヘブライ語／ペルシア語／ウルドゥー語のRTL 4言語を含む。RTL自動レイアウト切替および検索付き言語選択ダイアログに対応）
- Windows 11、macOS、Ubuntu、Debianで利用可能。openSUSE、Fedora、AlmaLinux、FreeBSD、NetBSD、OpenBSD向けに試験配布（対応OS版・CPUは下表を参照）

BSDの各配布物は、対象のOS版・CPUと検証記録に対応しています。確認範囲と導入手順は下記の各OS節を参照してください。

## ダウンロード

Microsoft Storeの日本・米国の掲載を確認しています。 [日本のMicrosoft Store](https://apps.microsoft.com/detail/9P5X2JFZRJC3?hl=ja-JP&gl=JP) · [米国のMicrosoft Store](https://apps.microsoft.com/detail/9P5X2JFZRJC3?hl=en-US&gl=US)

Folimeld 1.0.12.0（アプリ0.7.0、x64／ARM64）はMicrosoft Storeで公開済みです。日本・米国のStore掲載ページで0.7.0（Store パッケージ 1.0.12.0）の更新内容表示を確認しました。StoreのWeb掲載には数値版・CPU一覧が表示されません。全市場への配信完了と各CPUでの導入・更新は未確認です。

**Linux版は旧版（0.3.3・0.3.4を含む）もすべてプレリリース（試験配布）です。安定版やLatestへ昇格させません。** [Linux公開方針とチェックリスト](documentation/linux-prerelease-policy_ja.md)を参照してください。Windows・macOS・BSDの分類は変更しません。

Ubuntu／Debian向けFolimeld 0.3.4を試験配布として[GitHub Releases](https://github.com/tyamada/Folimeld/releases/tag/linux-v0.3.4)で公開しています。[Ubuntu/Debian/Kali amd64向け0.3.5 DEB試験版](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.3.5)、[openSUSE Tumbleweed 20261110 amd64向け0.3.5試験版](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed20261110-amd64-v0.3.5)、[openSUSE Leap 16.1 amd64向け0.3.5試験版](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-amd64-v0.3.5)、[Fedora 44 amd64向け0.3.5試験版](https://github.com/tyamada/Folimeld/releases/tag/fedora44-amd64-v0.3.5)、[Fedora 45 amd64向け0.3.5試験版](https://github.com/tyamada/Folimeld/releases/tag/fedora45-amd64-v0.3.5)と[AlmaLinux 9 amd64向け0.3.5試験版](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-amd64-v0.3.5)も公開しています。

Linux 0.3.3のパッケージ、対応ソースZIP、チェックサム、ビルド記録は[Linux版GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/linux-v0.3.3)から取得できます。FreeBSD版・NetBSD版・OpenBSD版は下記の専用Releaseで試験配布しています。Debian・UbuntuおよびBSD各環境の0.3.5向け更新・ビルド手順は[BSD・Linux 0.3.5更新・ビルド手順書](documentation/bsd-035-release-plan_ja.md)を参照してください。[Linux版の移行計画と実施記録](documentation/linux-release-migration_ja.md)も参照できます。互換性のため従来のリポジトリ内のダウンロードURLも維持しています。

| OS | CPU | 配布形式・版 | 公開先 |
| --- | --- | --- | --- |
| Windows 11 | x64 / ARM64 | Microsoft Store 1.0.12.0 | [Store版1.0.12.0の対応ソース（Release記載）](https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.12.0) |
| Windows 11 | x64 | Desktop インストーラー / 0.7.0.0（プレビュー） | [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-v0.7.0.0-preview.1) |
| Windows 11 | x64 | ソース＋uv / 0.7.0（プレビュー） | [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-v0.7.0-preview.1) |
| Windows 11 | x64 | uv tool install (Wheel) / 0.7.0 preview.1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-v0.7.0-preview.1) |
| Windows 11 | arm64 | Desktop インストーラー / 0.7.0.0（プレビュー） | [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-arm64-v0.7.0.0-preview.1) |
| Windows 11 | arm64 | ソース＋uv / 0.7.0（プレビュー） | [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-arm64-v0.7.0-preview.1) |
| Windows 11 | arm64 | uv tool install (Wheel) / 0.7.0 preview.1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-arm64-v0.7.0-preview.1) |
| macOS 15以降 | Apple Silicon（arm64） | Homebrew / 0.7.0（ソース配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/macos-source-v0.7.0) |
| Ubuntu 24.04.5 | arm64 | strict Snap / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-arm64-v0.7.0) |
| Kali 2026.3 | arm64 | DEB / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/kali-arm64-v0.7.0) |
| openSUSE Leap 16.1 | arm64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-arm64-v0.7.0) |
| openSUSE Tumbleweed 20261111 | arm64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed-arm64-v0.7.0) |
| Fedora 44 | arm64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/fedora44-arm64-v0.7.0) |
| Fedora 45 | arm64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/fedora45-arm64-v0.7.0) |
| AlmaLinux 9.8 | arm64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-arm64-v0.7.0) |
| Ubuntu 24.04.5 / Debian 13.7（ARM64 VMで検証） | arm64 | DEB / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.7.0) |
| Ubuntu 24.04.5 / Debian 13.7 / Kali Rolling 2026.3（WSL2／WSLgで検証） | amd64 | DEB / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.7.0) |
| Ubuntu 24.04.5（WSL2／WSLgで検証） | amd64 | strict Snap / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-amd64-v0.7.0) |
| Linux 汎用（Flatpak / Freedesktop 25.08、WSL2／WSLg の Wayland・X11 で検証） | amd64 | Flatpak / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/linux-flatpak-amd64-v0.7.0) |
| Linux 汎用（Flatpak / Freedesktop 25.08、Ubuntu 24.04 ARM64 VM で検証） | arm64 | Flatpak / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/linux-flatpak-arm64-v0.7.0) |
| Arch Linux（WSL2／WSLg の Wayland・X11 で検証） | x86_64 (`any`) | pacman / PKGBUILD / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/linux-arch-x86_64-v0.7.0) |
| Arch Linux ARM（aarch64 環境で検証） | aarch64 (`any`) | pacman / PKGBUILD / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/linux-arch-aarch64-v0.7.0) |
| openSUSE Tumbleweed 20261110（WSL2／WSLgで検証） | amd64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed-amd64-v0.7.0) |
| openSUSE Leap 16.1（WSL2／WSLgで検証） | amd64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-amd64-v0.7.0) |
| Fedora 44（WSL2／WSLgで検証） | amd64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/fedora44-amd64-v0.7.0) |
| Fedora 45（WSL2／WSLgで検証） | amd64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/fedora45-amd64-v0.7.0) |
| AlmaLinux 9.8（WSL2／WSLgで検証） | amd64 | RPM / 0.7.0-1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-amd64-v0.7.0) |
| FreeBSD 15.1 | amd64 | pkg / 0.7.0_1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/freebsd-v0.7.0_1) |
| FreeBSD 15.1 | aarch64 | pkg / 0.7.0_1（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/freebsd-aarch64-v0.7.0_1) |
| NetBSD 11.1 | amd64 | tgz / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/netbsd-v0.7.0) |
| NetBSD 11.1 | aarch64 | tgz / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/netbsd-aarch64-v0.7.0) |
| OpenBSD 8.0 | amd64 | 署名付き tgz / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/openbsd-v0.7.0) |
| OpenBSD 8.0 | arm64 | 署名付き tgz / 0.7.0（試験配布） | [Release](https://github.com/tyamada/Folimeld/releases/tag/openbsd-aarch64-v0.7.0) |

表の版番号は各配布先の版です。WindowsのStore版は日本・米国で提供しています。Linux 0.3.3（Ubuntu 22.04以降）の配布物と旧版の導入手順も下記に掲載しています。BSDのARM64は、FreeBSD・NetBSDで`aarch64`、OpenBSDで`arm64`と表記します。

> [!NOTE]
> Windowsの試験用バイナリとmacOSのローカル検証用アプリ・インストーラーは手元で管理します。公開ソースは各Releaseから取得できます。

### Windows 11のインストールと対応ソース

- **Microsoft Storeからインストール** — 上の日本または米国の掲載リンクを開き、Microsoft Storeで「入手」または「インストール」を選びます。完了後、スタートメニューからFolimeldを起動します。
- **ソースを取得** — [公開リポジトリのmain](https://github.com/tyamada/Folimeld/tree/main)の「Code → Download ZIP」またはGitから、Windows用コードとビルドスクリプトを取得できます。
- **Store版1.0.12.0の対応ソース（Release記載）** — [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.12.0) · [ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.12.0/Folimeld-1.0.12.0-windows-source.zip) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.12.0/SHA256SUMS.txt) · [提出物との対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.12.0/source-association.json)。対応記録にはx64・ARM64両CPUの提出MSIX・実行ファイルとソースZIPのSHA-256が記載されています。第三者依存ライブラリのソースアーカイブはこのZIPに含まれません。GitHubがタグから自動生成するソースアーカイブとは区別してください。
- **旧Store版1.0.11.0の対応ソース（Release記載）** — [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.11.0) · [ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.11.0/Folimeld-1.0.11.0-windows-source.zip) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.11.0/SHA256SUMS.txt) · [提出物との対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.11.0/source-association.json)。
- **旧Store版1.0.10.0の対応ソース（Release記載）** — [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.10.0) · [ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.10.0/Folimeld-1.0.10.0-windows-source.zip) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.10.0/SHA256SUMS.txt) · [提出物との対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.10.0/source-association.json)。
- **旧Store版1.0.9.0の対応ソース（Release記載）** — [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.9.0) · [ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.9.0/Folimeld-1.0.9.0-windows-source.zip) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.9.0/SHA256SUMS.txt) · [提出物との対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.9.0/source-association.json)。
- **旧Store版1.0.8.0の対応ソース（Release記載）** — [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.8.0) · [x64 ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.8.0/Folimeld-1.0.8.0-windows-x64-source.zip) · [ARM64 ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.8.0/Folimeld-1.0.8.0-windows-arm64-source.zip) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.8.0/SHA256SUMS.txt) · [提出物との対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.8.0/source-association.json)。
- **旧Store版1.0.4.0 x64／ARM64の対応ソース** — [Release](https://github.com/tyamada/Folimeld/releases/tag/windows-store-v1.0.4.0) · [ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.4.0/Folimeld-1.0.4.0-windows-source.zip) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.4.0/SHA256SUMS.txt) · [提出物との対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.4.0/source-association.json) · [補足台帳](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.4.0/source-manifest-supplement.json)。対応記録には両CPUのMSIX・実行ファイルと両ソースZIPのSHA-256を記載しています。ソースZIPは変更せず、元の内部台帳にない2ファイルを補足台帳に記録しています。第三者依存ライブラリのソースアーカイブはこれらのZIPに含まれません。
- **旧Store版1.0.1.0 x64の対応ソース** — [ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.1.0/Folimeld-1.0.1.0-windows-x64-source.zip) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.1.0/SHA256SUMS.txt) · [提出物との対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-store-v1.0.1.0/source-association.json)。公開用ZIPでは文書3件を公開向けに整理し、アプリコードとビルド用ファイルは提出時のソースと同一です。

Windows 11版の標準配布経路はMicrosoft Storeです。Store向けMSIXの開発手順は[開発ガイド](DEVELOPMENT_ja.md)を参照してください。

### Windows 11 ソース＋uv版プレビュー（x64 / ARM64）

[**Folimeld 0.3.7 Windows x64 uv版プレビュー**](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-v0.3.7-preview.1) および [**Folimeld 0.3.7 Windows ARM64 uv版プレビュー**](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-arm64-v0.3.7-preview.1) を追加の配布経路として公開しています。Microsoft Store配布は引き続き標準のWindows配布経路です。このプレビューはMSIXや単独EXEではありません。旧x64 [0.3.5プレビュー](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-v0.3.5-preview.1) や旧ARM64 [0.3.5プレビュー](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-arm64-v0.3.5-preview.1) も引き続き入手できます。

- **x64版**: [ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-uv-v0.3.7-preview.1/Folimeld-0.3.7-windows-x64-uv-source-6841276-candidate1.zip) · [内部台帳](https://github.com/tyamada/Folimeld/releases/download/windows-uv-v0.3.7-preview.1/source-manifest.json) · [コミット対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-uv-v0.3.7-preview.1/SOURCE-ASSOCIATION.txt) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-uv-v0.3.7-preview.1/SHA256SUMS.txt)
- **ARM64版**: [ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-uv-arm64-v0.3.7-preview.1/Folimeld-0.3.7-windows-arm64-uv-source-bc5c14d-candidate1.zip) · [内部台帳](https://github.com/tyamada/Folimeld/releases/download/windows-uv-arm64-v0.3.7-preview.1/source-manifest.json) · [コミット対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-uv-arm64-v0.3.7-preview.1/SOURCE-ASSOCIATION.txt) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-uv-arm64-v0.3.7-preview.1/SHA256SUMS.txt)
- 専用フォルダーの `.venv` と `.uv-runtime` を使用し、設定・ログは `%LOCALAPPDATA%\Folimeld-UV` へ分離保存されます。詳細とライセンス情報は各Release本文と[同梱手順書](documentation/windows-uv-source_ja.md)を参照してください。

#### 1. 事前準備

- **対象OS**: Windows 11 x64（x86_64）または Windows 11 ARM64（Surface Pro 11等のCopilot+ PC / Snapdragon X Elite）。
- **必要なツール**:
  - **PowerShell 7.2 以降 (`pwsh`)**: Windows標準の Windows PowerShell 5.1 ではなく、PowerShell 7 を使用します（未導入の場合は `winget install --id Microsoft.PowerShell -e` 等で導入可能）。
  - **tar.exe**: Windows標準ツール（`C:\Windows\System32\tar.exe`。通常は標準搭載）。
- **インターネット接続**: インストールスクリプト実行時に固定CPython、uv、および依存14件を取得します。
- **実行権限**: 通常ユーザー権限で実行します。Python本体やuvの事前手動インストール、管理者権限、PATH変更、実行ポリシー変更は不要です。
- **アーキテクチャ別の取得ランタイム（スクリプト実行時に自動取得・検証）**:
  - **x64**: CPython 3.12.16 (python-build-standalone) + uv 0.13.8 x86_64
  - **ARM64**: CPython 3.12.10（Python Software Foundation公式署名済み NuGetパッケージ）+ uv 0.13.8 aarch64。有効なAuthenticode署名を持つ公式Python上で動作するため、**Windows 11のSmart App Control（スマート アプリ コントロール）有効環境でもブロック通知を誘発せず安全に動作**します。

#### 2. GitHubから入手するファイル

ご利用のPCのアーキテクチャ（x64 または ARM64）に応じたZIPアーカイブをダウンロードします（例: `$HOME\Downloads`）：

- **x64版**: [**Folimeld-0.3.7-windows-x64-uv-source-6841276-candidate1.zip**](https://github.com/tyamada/Folimeld/releases/download/windows-uv-v0.3.7-preview.1/Folimeld-0.3.7-windows-x64-uv-source-6841276-candidate1.zip)（SHA-256: `1B1C91F5E9346CD5C4E66D9A9353C3E79D970F349C35DF18ABD3E25055449747`）
- **ARM64版**: [**Folimeld-0.3.7-windows-arm64-uv-source-bc5c14d-candidate1.zip**](https://github.com/tyamada/Folimeld/releases/download/windows-uv-arm64-v0.3.7-preview.1/Folimeld-0.3.7-windows-arm64-uv-source-bc5c14d-candidate1.zip)（SHA-256: `59CEA1C9B1BAD141B706EDBC4333558DD52DDBEB658D15D1A19DEE00C5CE5CC3`）

#### 3. 展開場所とインストール（SHA-256照合と未署名スクリプトのブロック解除）

通常権限のPowerShell 7.2以降で実行します。ダウンロードしたZIPのSHA-256を照合し、存在しない新規専用フォルダー（例: `$HOME\Folimeld-uv-0.3.7`）へ展開します。

```powershell
$ErrorActionPreference = 'Stop'

# アーキテクチャに応じたファイルと期待ハッシュを選択
if ([System.Runtime.InteropServices.RuntimeInformation]::ProcessArchitecture -match 'Arm64') {
    $zip = Join-Path $HOME 'Downloads\Folimeld-0.3.7-windows-arm64-uv-source-bc5c14d-candidate1.zip'
    $expected = '59CEA1C9B1BAD141B706EDBC4333558DD52DDBEB658D15D1A19DEE00C5CE5CC3'
    $destination = Join-Path $HOME 'Folimeld-uv-0.3.7'
} else {
    $zip = Join-Path $HOME 'Downloads\Folimeld-0.3.7-windows-x64-uv-source-6841276-candidate1.zip'
    $expected = '1B1C91F5E9346CD5C4E66D9A9353C3E79D970F349C35DF18ABD3E25055449747'
    $destination = Join-Path $HOME 'Folimeld-uv-0.3.7'
}

# 1. SHA-256 照合
if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) {
    throw 'ZIP SHA-256 mismatch. Stop without extracting or running it.'
}

# 2. 専用フォルダーへ展開
if (Test-Path -LiteralPath $destination) {
    throw 'Destination already exists. Choose a new dedicated folder.'
}
Expand-Archive -LiteralPath $zip -DestinationPath $destination

# 3. install_uv.ps1 のブロック解除とインストール実行
$scripts = @(Get-ChildItem -LiteralPath $destination -Recurse -File -Filter 'install_uv.ps1')
if ($scripts.Count -ne 1) {
    throw 'Expected exactly one install_uv.ps1. Stop without running it.'
}
$installer = $scripts[0].FullName
Unblock-File -LiteralPath $installer
Push-Location -LiteralPath $scripts[0].DirectoryName
try {
    pwsh -NoProfile -File $installer
    if ($LASTEXITCODE -ne 0) { throw 'Installation failed. Retain the error and installation records.' }
}
finally {
    Pop-Location
}
```

SHA-256不一致では展開・実行せず停止します。照合したZIPを新規展開し、見つかった`install_uv.ps1`が1件であることを確認して、その1ファイルだけを`Unblock-File`でブロック解除します。ZIPやフォルダー全体の一括ブロック解除は行いません。

#### 4. 起動とデータ保存先

- **起動方法**: 導入後は`install_uv.ps1`と同じフォルダーに作成される「**Folimeld UV**」ショートカットから起動します。詳細ログ付きの起動には「**Folimeld UV diagnostics**」を使用します。
- **設定・ログの保存先**: `%LOCALAPPDATA%\Folimeld-UV` へ保存され、Store版・Desktop版・uv tool版と分離されます。
- **注意点**: `main.py` は直接起動しません。仮想環境内のパスが固定されるため、導入後のフォルダーは移動・改名しないでください。

### Windows 11 uv tool install 版プレビュー（Pure Python Wheel / x64・ARM64）

[**Folimeld 0.3.7 preview.1 Windows x64 uv tool install 版プレビュー**](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-v0.3.7-preview.1) および [**Folimeld 0.3.7 preview.1 Windows ARM64 uv tool install 版プレビュー**](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-arm64-v0.3.7-preview.1) を、Microsoft Store版・Desktop版・既存のソース＋uv版とは独立した追加経路として公開しています。GitHub Releasesで配布するPure Python Wheel（`folimeld-<version>-py3-none-any.whl`）を`uv tool install`で隔離ツール環境へ導入します。詳細は[uv tool install版仕様・導入手順](documentation/windows-uv-tool_ja.md)を参照してください。

**0.3.7 preview.1（2026年11月公開）** は、ファイルメニューまたはPDF未読込時の案内の「サンプルPDFを開く…」から、サンプルPDFマンガを1冊ずつ取得できます。言語フィルター（初期値はアプリ／システム言語）、最新話から／1話からの表示順、著作権・CC BY 4.0の表示に対応し、取得したPDFのSHA-256を検証して編集用の作業コピーを開きます。PDF本体は同梱せず、初回取得には通信が必要です。[ブラウザーでサンプルPDF集約ページを開く](https://tyamada.github.io/manga-prompt-kit/samples/ja/)こともできます。

通常利用には引き続きMicrosoft Store版を推奨します。**Store版1.0.1.0にはこの取得機能は含まれず、今回の公開はStore版の更新ではありません。** x64およびARM64 0.3.7では新規導入・オンライン一覧・日本語マンガ1冊の取得／検証・8ページ表示・別名保存・再読込・終了を確認し、公開ファイルのサイズ・SHA-256も再取得して照合済みです。新候補での3ワーカー実機PID観測、更新／旧版復帰、Store版との併存、複数倍率は未確認です。

旧x64 [0.3.5 preview.1](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-v0.3.5-preview.1) と [0.3.6 preview.1](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-v0.3.6-preview.1)、旧ARM64 [0.3.5 preview.1](https://github.com/tyamada/Folimeld/releases/tag/windows-uv-tool-arm64-v0.3.5-preview.1) も引き続き入手できます。リンク先のuv tool版仕様・導入手順には旧0.3.5の記録が含まれるため、0.3.7のファイル名・ハッシュ・導入コマンドは本節または0.3.7のReleaseを参照してください。


- **x64版**: [Pure Python Wheel](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/folimeld-0.3.7-py3-none-any.whl) · [依存ロック](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/requirements-windows-uv.lock) · [ランタイム定義](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/windows-uv-runtime.json) · [対応ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/Folimeld-0.3.7-windows-x64-uv-tool-source.zip) · [内部台帳](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/source-manifest.json) · [コミット対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/SOURCE-ASSOCIATION.txt) · [第三者告知](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/THIRD-PARTY-NOTICES.txt) · [依存ソース台帳](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/DEPENDENCY-SOURCES.json) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/SHA256SUMS.txt)
- **ARM64版**: [Pure Python Wheel](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/folimeld-0.3.7-py3-none-any.whl) · [依存ロック](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/requirements-windows-arm64-uv.lock) · [ランタイム定義](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/windows-arm64-uv-runtime.json) · [対応ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/Folimeld-0.3.7-windows-arm64-uv-tool-source.zip) · [内部台帳](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/source-manifest.json) · [コミット対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/SOURCE-ASSOCIATION.txt) · [第三者告知](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/THIRD-PARTY-NOTICES.txt) · [依存ソース台帳](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/DEPENDENCY-SOURCES.json) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/SHA256SUMS.txt)
- CPython 3.12.x（マイナー一致）と固定ランタイム依存14件（ロックファイルのSHA-256ハッシュ照合付き）を要求します。
- 設定とログは`%LOCALAPPDATA%/Folimeld-UV-Tool`へ保存し、Store版・Desktop版（`Folimeld-Desktop`）・ソース＋uv版（`Folimeld-UV`）の設定やレジストリ関連付けを変更しません。多重起動防止には`Local\Folimeld-UV-Tool` Mutexを使用します。

#### 1. 事前準備

Windows 11（x64 または ARM64）とuv本体が必要です。通常権限のPowerShellで `uv --version` が動く状態にします。uv未導入の場合は以下で導入し、PowerShellを開き直してください。

```powershell
winget install --id=Astral.uv -e
uv --version
```

- **Python 3.12の事前手動インストールは不要です。** `--python 3.12` は、適合するPythonがない場合に標準設定のuvでCPython 3.12.xを取得します。
- **Smart App Control（スマート アプリ コントロール）対応**: uv tool管理下の署名済みPythonインタプリタにより実行されるため、ARM64環境でもブロック通知を誘発することなく安全に動作します。

#### 2. GitHubから入手するファイル

次の**2ファイルを同じフォルダー**（例: Downloads）へ保存してください。

1. **アプリ本体のPure Python Wheel** — x64・ARM64ともに `folimeld-0.3.7-py3-none-any.whl`。
   - x64 Release: [folimeld-0.3.7-py3-none-any.whl](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/folimeld-0.3.7-py3-none-any.whl)（SHA-256: `9438F033436BDB1B73A1B377934BB1F88F1ED2109948F71C81BC30D8083C5E21`）
   - ARM64 Release: [folimeld-0.3.7-py3-none-any.whl](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/folimeld-0.3.7-py3-none-any.whl)（SHA-256: `6404BD488860565051D6D8596934EDBAC8C07B746845D05E29C16D41D912726B`）
2. **依存ロックファイル** — 依存14パッケージの版と各アーキテクチャ用wheelのSHA-256を記録した固定入力。
   - x64用: [**requirements-windows-uv.lock**](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-v0.3.7-preview.1/requirements-windows-uv.lock)（SHA-256: `7E994B4C231536FB5C53D79959761BC426BD9FF9585B578165F1FD67EC19077F`）
   - ARM64用: [**requirements-windows-arm64-uv.lock**](https://github.com/tyamada/Folimeld/releases/download/windows-uv-tool-arm64-v0.3.7-preview.1/requirements-windows-arm64-uv.lock)（SHA-256: `B30019EC8BB3DDD9C15CEBB093432CD309566A6792B3EBCCDE821964B5054B67`）

#### 3. 実行場所と保存先

コマンドは**2ファイルを保存したフォルダー**で実行します。通常は `C:\Users\<ユーザー名>\Downloads` です。Downloadsを移動している場合や別の保存場所を使う場合は、以下の移動先を変更してください。

ソース＋uv版の `install_uv.ps1` と異なり、カレントフォルダーに `.venv` は作成しません。

- **ツール仮想環境**: `uv tool dir` の返す場所の `folimeld` 配下。既定例は `%APPDATA%\uv\data\tools\folimeld\`。
- **起動コマンド**: `uv tool dir --bin` の返す場所の `folimeld.exe`（GUI）と `folimeld-console.exe`（診断用）。既定例は `%USERPROFILE%\.local\bin\`。
- **設定・ログ**: `%LOCALAPPDATA%\Folimeld-UV-Tool\`。Store版・Desktop版・ソース＋uv版と分離します。

保存先は環境変数等で変わるため、実際の場所を確認してください。

```powershell
uv tool dir
uv tool dir --bin
```

**導入成功後は、ダウンロードしたWheelとlockを移動・削除しても導入済みアプリは動作します。** 再導入用に両ファイルとハッシュを保管することを推奨します。uv管理下の環境や使用中のPythonは削除しないでください。

#### 4. SHA-256照合と導入

以下は新規導入用です。旧uv tool版とは設定・ログを共有します。既存導入を強制更新する手順ではなく、更新・旧版復帰の受入確認は未実施です。既存の設定・Wheel・lockは復帰用に保管してください。

```powershell
$ErrorActionPreference = 'Stop'

# 保存場所が異なる場合は変更
Set-Location -LiteralPath (Join-Path $HOME 'Downloads')

# アーキテクチャに応じたSHA-256照合と導入
if ([System.Runtime.InteropServices.RuntimeInformation]::ProcessArchitecture -match 'Arm64') {
    if ((Get-FileHash -LiteralPath .\folimeld-0.3.7-py3-none-any.whl -Algorithm SHA256).Hash -ne '6404BD488860565051D6D8596934EDBAC8C07B746845D05E29C16D41D912726B') {
        throw 'Wheel SHA-256 mismatch.'
    }
    if ((Get-FileHash -LiteralPath .\requirements-windows-arm64-uv.lock -Algorithm SHA256).Hash -ne 'B30019EC8BB3DDD9C15CEBB093432CD309566A6792B3EBCCDE821964B5054B67') {
        throw 'Lock SHA-256 mismatch.'
    }
    uv tool install --python 3.12 --with-requirements .\requirements-windows-arm64-uv.lock --no-build .\folimeld-0.3.7-py3-none-any.whl
} else {
    if ((Get-FileHash -LiteralPath .\folimeld-0.3.7-py3-none-any.whl -Algorithm SHA256).Hash -ne '9438F033436BDB1B73A1B377934BB1F88F1ED2109948F71C81BC30D8083C5E21') {
        throw 'Wheel SHA-256 mismatch.'
    }
    if ((Get-FileHash -LiteralPath .\requirements-windows-uv.lock -Algorithm SHA256).Hash -ne '7E994B4C231536FB5C53D79959761BC426BD9FF9585B578165F1FD67EC19077F') {
        throw 'Lock SHA-256 mismatch.'
    }
    uv tool install --python 3.12 --with-requirements .\requirements-windows-uv.lock --no-build .\folimeld-0.3.7-py3-none-any.whl
}

if ($LASTEXITCODE -ne 0) { throw 'uv tool install failed.' }
```

#### 5. 起動

起動コマンドの保存先がPATHに含まれていれば、**どのフォルダーからでも**起動できます。

```powershell
# 通常起動（コンソールなしGUI）
folimeld

# 診断起動（コンソール出力）
folimeld-console
```

> [!TIP]
> `warning: ... is not on your PATH` と表示された場合は、`uv tool update-shell` を1回実行してPowerShellを開き直してください。このコマンドはユーザーのシェル/PATH設定を更新します。PC全体の実行ポリシー変更は不要です。

アンインストールは `uv tool uninstall folimeld`（設定・ログは保持されます）。

### Windows 11 Desktop インストーラー版プレビュー（PyInstaller onedir + Inno Setup / x64・ARM64）

Python・uv・PowerShellの事前導入を不要としたユーザー単位インストーラー [**Folimeld 0.3.7.0 Windows x64 Desktop プレビュー**](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-v0.3.7.0-preview.1) および [**Folimeld 0.3.7.0 Windows ARM64 Desktop プレビュー**](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-arm64-v0.3.7.0-preview.1) を試験公開しています。Microsoft Store配布は引き続き標準のWindows配布経路として維持し、Store版・ソース＋uv版・`uv tool install`版とは導入先・設定・ログ・Mutexを分離しています。旧x64 [0.3.5.0プレビュー](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-v0.3.5.0-preview.1) や旧ARM64 [0.3.5.0プレビュー](https://github.com/tyamada/Folimeld/releases/tag/windows-desktop-arm64-v0.3.5.0-preview.1) も引き続き入手できます。詳細は[Desktop版仕様・検証記録](documentation/windows-desktop-build_ja.md)と[版別ソース案内](documentation/windows-desktop-sources_ja.md)を参照してください。

- **x64版**: [Setup EXE](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/Folimeld-Desktop-0.3.7.0-x64-setup.exe) · [対応ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/Folimeld-0.3.7.0-windows-x64-desktop-source.zip) · [ペイロード台帳](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/payload-review.json) · [内部ソース台帳](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/source-manifest.json) · [コミット対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/SOURCE-ASSOCIATION.txt) · [第三者告知](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/THIRD-PARTY-NOTICES.txt) · [依存ソース台帳](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/DEPENDENCY-SOURCES.json) · [CRT利用者告知](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/CRT-USER-NOTICE_ja.txt) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/SHA256SUMS.txt)
- **ARM64版**: [Setup EXE](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/Folimeld-Desktop-0.3.7.0-arm64-setup.exe) · [対応ソースZIP](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/Folimeld-0.3.7.0-windows-arm64-desktop-source.zip) · [ペイロード台帳](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/payload-review.json) · [内部ソース台帳](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/source-manifest.json) · [コミット対応記録](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/SOURCE-ASSOCIATION.txt) · [第三者告知](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/THIRD-PARTY-NOTICES.txt) · [依存ソース台帳](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/DEPENDENCY-SOURCES.json) · [CRT利用者告知](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/CRT-USER-NOTICE_ja.txt) · [SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/SHA256SUMS.txt)

#### 1. 事前準備

- **対象OS**: Windows 11 x64（x86_64）または Windows 11 ARM64（Surface Pro 11等のCopilot+ PC / Snapdragon X Elite）。各アーキテクチャのネイティブバイナリで動作します。
- **必要なツール・ランタイム**:
  - Python、uv、PowerShellの事前インストールは**不要**です。必要なPython 3.12ランタイム、PyQt6、依存ライブラリ、Microsoft VC++ Runtime（CRT）がすべて内包（onedir形式）されています。
- **実行権限**: 通常ユーザー権限で動作します（管理者権限・UAC昇格は不要）。
- **インターネット接続**: インストーラー内に全ファイルが含まれるため、インストール作業はオフラインでも実行可能です。

#### 2. GitHubから入手するファイル

ご利用のPCのアーキテクチャに応じたインストーラーをダウンロードします（例: `$HOME\Downloads`）：

- **x64版**: [**Folimeld-Desktop-0.3.7.0-x64-setup.exe**](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-v0.3.7.0-preview.1/Folimeld-Desktop-0.3.7.0-x64-setup.exe)（約47.6 MiB、SHA-256: `61FACDA4B930738AF3839472750D7913790003BC10BA89C8626AE33A1ECE4A01`）
- **ARM64版**: [**Folimeld-Desktop-0.3.7.0-arm64-setup.exe**](https://github.com/tyamada/Folimeld/releases/download/windows-desktop-arm64-v0.3.7.0-preview.1/Folimeld-Desktop-0.3.7.0-arm64-setup.exe)（約37.8 MB、SHA-256: `EA58DB0103BBCF94E9118B45914F3E6292EEA03E08FAFC254DDDFA258DFCCC36`）

#### 3. SHA-256照合とインストール手順

1. **SHA-256照合**:
   ダウンロードしたフォルダーでPowerShellを開き、ハッシュを照合します。不一致の場合は実行せず破棄してください。
   ```powershell
   $ErrorActionPreference = 'Stop'
   Set-Location -LiteralPath (Join-Path $HOME 'Downloads')

   if ([System.Runtime.InteropServices.RuntimeInformation]::ProcessArchitecture -match 'Arm64') {
       $file = '.\Folimeld-Desktop-0.3.7.0-arm64-setup.exe'
       $expected = 'EA58DB0103BBCF94E9118B45914F3E6292EEA03E08FAFC254DDDFA258DFCCC36'
   } else {
       $file = '.\Folimeld-Desktop-0.3.7.0-x64-setup.exe'
       $expected = '61FACDA4B930738AF3839472750D7913790003BC10BA89C8626AE33A1ECE4A01'
   }

   if ((Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -ne $expected) {
       throw 'Installer SHA-256 mismatch. Stop without running it.'
   }
   ```
2. **インストーラーの実行**:
   インストーラーEXEを実行します。未署名試験版のため Windows SmartScreen の警告（「Windows によって PC が保護されました」）が表示された場合は、「**詳細情報**」をクリックして「**実行**」を選択してください。
   > [!NOTE]
   > **Windows 11 Smart App Control（スマート アプリ コントロール）に関するご案内**
   > Windows 11（特にARM64 Copilot+ PC）でSmart App Controlが有効（強制）な環境では、Webからダウンロードされた未署名バイナリに対して「アプリの一部がブロックされました」と通知される場合があります。
   > - 本インストーラーを実行する際、ブロックされた場合はファイルのプロパティで「許可する」を選択して実行してください。
   > - ブロック通知を完全に回避したい場合は、PSF公式署名済みCPythonを使用する **[ソース＋uv版](#windows-11-ソースuv版プレビューx64--arm64)** または **[uv tool install版](#windows-11-uv-tool-install-版プレビューpure-python-wheel--x64arm64)** をご利用ください。
3. **ウィザードの進行**:
   - **同意画面**: 表示される英語原文ライセンスは同梱の Microsoft Visual C++ Runtime（x64: `14.44.35211.0` / ARM64: `14.52.37029.0`）のみに適用されます。「同意する」を選択して「次へ」をクリックします（Folimeld本体はAGPL-3.0、各OSSの告知は導入後の `_internal\licenses\` に収録）。
   - **インストール先**: 既定では管理者不要の `%LOCALAPPDATA%\Programs\Folimeld-Desktop\versions\<版>`（x64: `0.3.7.0` / ARM64: `0.3.7.0`）へ導入されます。通常はそのまま「次へ」をクリックします。
   - **追加タスク**: 必要に応じてデスクトップショートカット作成を選択し、「インストール」をクリックして完了させます（終了時の自動起動はしません）。

#### 4. 起動とデータ保存先

- **起動方法**:
  - スタートメニューの「**Folimeld Desktop**」グループ内の「**Folimeld Desktop**」ショートカットをクリックして起動します（デスクトップショートカットを作成した場合はそちらからも起動可能）。
  - 実体バイナリ: `%LOCALAPPDATA%\Programs\Folimeld-Desktop\versions\<版>\FolimeldDesktop.exe`
- **設定・ログの保存先**:
  - 設定: `%LOCALAPPDATA%\Folimeld-Desktop\settings\settings.ini`
  - ログ: `%LOCALAPPDATA%\Folimeld-Desktop\logs\<版>\<起動ID>\folimeld.log`
  - Store版・ソース＋uv版・uv tool版とは完全に分離されています。
- **多重起動とアンインストール**:
  - アプリ実行中は `Local\Folimeld-Desktop` Mutex を保持し、多重起動や実行中の更新・アンインストールを安全に防止します。
  - アンインストールはWindows「設定」→「インストールされているアプリ」から実行します。アプリ本体ファイルとショートカットが削除され、設定やログは保持されます。

### macOS版をHomebrewでインストール

Folimeld 0.3.7のHomebrew配布は、**Apple Silicon（arm64）搭載のMacでmacOS 15 Sequoia以降**が対象です。Homebrewを導入した環境で、ターミナルから次を実行します。

```sh
brew install --build-from-source tyamada/tap/folimeld
folimeld
```

HomebrewがPython 3.14とアプリ専用の依存環境を用意し、`launch_homebrew.py` 経由でSponsorsメニューが有効化された状態で `folimeld` のPDF編集画面が開きます。

[macOS版0.7.0のGitHub Release](https://github.com/tyamada/Folimeld/releases/tag/macos-source-v0.7.0)から[ソースアーカイブ](https://github.com/tyamada/Folimeld/releases/download/macos-source-v0.7.0/folimeld-0.7.0-source.tar.gz)と[SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/macos-source-v0.7.0/SHA256SUMS.txt)を取得できます。

### Ubuntu / Debian版を直接ダウンロード

#### Folimeld 0.3.4

| パッケージ | 対応ディストリビューション | ダウンロード |
| --- | --- | --- |
| DEB | Ubuntu 24.04 / Debian 13 | [amd64](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.4/folimeld_0.3.4_amd64.deb) / [ARM64](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.4/folimeld_0.3.4_arm64.deb) |
| Snap | Ubuntu 24.04（snapdが必要） | [amd64](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.4/folimeld_0.3.4_amd64.snap) / [ARM64](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.4/folimeld_0.3.4_arm64.snap) |

[Linux版0.3.4のGitHub Release](https://github.com/tyamada/Folimeld/releases/tag/linux-v0.3.4)に対応ソースとビルド記録を掲載しています。ダウンロードしたファイルは[SHA256SUMS.txt](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.4/SHA256SUMS.txt)と照合できます。

#### Folimeld 0.3.3

バージョン **0.3.3 / x86_64（amd64）**：

- [x86_64版debパッケージをダウンロード](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.3/folimeld_0.3.3_amd64.deb)（Ubuntu 22.04以降 / Debian 13）
- [x86_64版Snapパッケージをダウンロード](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.3/folimeld_0.3.3_amd64.snap)（snapdが必要）
- [SHA-256チェックサム](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.3/folimeld_0.3.3_SHA256SUMS.txt)
- [ビルド時のソースと対応記録](https://github.com/tyamada/Folimeld/releases/tag/linux-v0.3.3)

ダウンロード先のフォルダーで、使用するパッケージのインストールコマンドを実行してください。

```bash
# deb版
sudo apt install ./folimeld_0.3.3_amd64.deb

# Snap版
sudo snap install --dangerous ./folimeld_0.3.3_amd64.snap
```

バージョン **0.3.3 / arm64（AArch64）**：

- [arm64版debパッケージをダウンロード](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.3/folimeld_0.3.3_arm64.deb)（Ubuntu 22.04以降 / Debian 13）
- [arm64版Snapパッケージをダウンロード](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.3/folimeld_0.3.3_arm64.snap)（snapdが必要）
- [SHA-256チェックサム](https://github.com/tyamada/Folimeld/releases/download/linux-v0.3.3/folimeld_0.3.3_SHA256SUMS.txt)
- [ビルド時のソースと対応記録](https://github.com/tyamada/Folimeld/releases/tag/linux-v0.3.3)

```bash
# arm64 deb版
sudo apt install ./folimeld_0.3.3_arm64.deb

# arm64 Snap版
sudo snap install --dangerous ./folimeld_0.3.3_arm64.snap
```

Debian 13ではUbuntu版と同じdebパッケージを使用します。最小構成の環境で `Fontconfig error: Cannot load default config file` が表示される場合は、`sudo apt install fontconfig-config` を実行してください。Debian 13.6および13.7のamd64環境（WSL2 / WSLg、X11）でPDFの表示・ページ移動・回転・保存・再読込を確認しています。詳しくは[Debianでの検証記録](documentation/debian-wsl-verification_ja.md)を参照してください。arm64環境（WSL2）でもdebのインストールとPDFを指定した起動を確認済みです。

### Ubuntu／Debian ARM64 DEB 0.3.5試験版

[**0.7.0 ARM64 DEB**](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.7.0)を公開しました（[検証記録](documentation/linux-arm64-070-verification.txt)）。旧版 [**0.6.0 ARM64 DEB**](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.6.0)、[**0.5.0 ARM64 DEB**](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.5.0)、[**0.4.0 ARM64 DEB**](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.4.0)、[**0.3.11 ARM64 DEB**](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.3.11) および [**0.3.5 ARM64 DEB**](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.3.5) も引き続き入手できます。Ubuntu 24.04.5／Debian 13.7 ARM64の一般ユーザーXorgで回転・Undo/Redo・移動・白紙挿入/削除・別名保存・日本語名の再読込・画像変換/保存・正常終了、削除再導入と文書/設定保持を今回確認。保存PDFの内部照合、ARM64の409テスト合格（9 skip）、最小Ubuntu環境での起動、同一VMの別ビルド先でDEBのバイト一致も確認しています。961ソース入力と210 AArch64実体の対応資料、全16添付の公開後再ダウンロード照合を提供します。日本語IME・Wayland・実機ARM・暗号化/フォームGUIは今回未再試験。既存公開物とlatestは保持しています。[検証・制約](documentation/linux-deb-arm64-035-validation_ja.md)。

```bash
sudo apt install ./folimeld_0.3.5_arm64.deb
```

### Ubuntu / Debian ARM64 DEB修正試験版

[**0.3.4+fix1 ARM64 DEB**](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-arm64-v0.3.4-fix1)は、画像変換後の終了クラッシュを修正する試験版です。Ubuntu 24.04.5 ARM64の一般ユーザーXorgで画像変換・保存・再起動後の再読込・破棄終了・削除再導入を確認しました。Debian 13.7 ARM64の通常PDF受入は同一DEBの2026年11月11日の記録で、今回未再実行です。DEB・正確な対応ソース・依存ソースと告知・検証範囲はReleaseに掲載しています。既存0.3.4/Snapとamd64版は保持しています。

### Ubuntu ARM64 strict Snap 0.3.5試験版

[**0.3.7 ARM64 strict Snap**](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-arm64-v0.3.7)を公開しました（[検証記録](documentation/linux-arm64-037-verification.txt)）。旧版 [**0.3.5 ARM64 strict Snap**](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-arm64-v0.3.5) も引き続き入手できます。Ubuntu24.04.5 ARM64の一般ユーザーXorgで主要PDF編集・保存・日本語名再読込・画像変換/保存・正常終了、旧版更新と同一候補再導入・文書/設定保持を確認。実行中と再導入後のAppArmor enforce・Seccomp2、通常文書の読込成功と合成の隠しホーム/未接続媒体への読込拒否も記録しました。同一VMの別ビルド先でSnap一致、968ソース入力と内部210/外側11 AArch64実体の対応、全16添付の公開後再取得を照合済みです。Snap Store署名のないGitHub配布で、外部content/base Snapをsnapdから取得します。完全削除再導入・IME・Wayland・実機ARM等は今回未検証。[検証・制約](documentation/linux-snap-arm64-035-validation_ja.md)。

```bash
sudo snap install --dangerous ./folimeld_0.3.5_arm64.snap
```

### Ubuntu amd64 strict Snap 0.3.5試験版

[**0.3.5 amd64 strict Snap**](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-amd64-v0.3.5)を公開しました。Ubuntu 24.04.5 LTS amd64（WSL2 / WSLg）環境にて、core24 ベースの strict Snap パッケージのビルド・更新導入・デスクトップ拡張機能および各プラグ接続、offscreen での起動・動作確認を完了しています。[検証・制約](documentation/linux-snap-amd64-035-validation_ja.md)。

```bash
sudo snap install --dangerous ./folimeld_0.3.5_amd64.snap
```

### Ubuntu ARM64 strict Snap修正試験版

[**0.3.4+fix1 ARM64 Snap**](https://github.com/tyamada/Folimeld/releases/tag/linux-snap-arm64-v0.3.4-fix1)は同じ終了クラッシュ修正のstrict Snap試験版です。Ubuntu 24.04.5 ARM64/HVFの一般ユーザーXorgで画像変換・保存・終了0、同一候補x5→x6再導入とPDF/設定保持を確認しました。再試験の1件はOS自動更新によるXorg再起動で中断・終了1となり、更新完了後に再読込・再変換・破棄終了0を確認しました。AppArmor enforce・Seccomp 2を実測しています。ローカル導入するGitHub配布で、Snap Store署名はありません。制約・正確な対応ソース・告知はReleaseを参照してください。

### Ubuntu / Debian / Kali amd64 DEB試験版

2026年11月13日（日本時間）公開の**Folimeld 0.3.5**は、Ubuntu 24.04で生成し、専用Ubuntu 24.04.4/24.04.5・Debian 13.6/13.7・Kali Rolling 2026.3のWSL2／WSLgで検証したamd64 DEB試験版です。既存0.3.4のDEB/SnapとARM64配布物は保持しています。glibc 2.39以上と、Ubuntuでは公式universeリポジトリが必要です。

- [amd64 DEB](https://github.com/tyamada/Folimeld/releases/download/linux-deb-amd64-v0.3.5/folimeld_0.3.5_amd64.deb)
- [SHA256SUMS.txt](https://github.com/tyamada/Folimeld/releases/download/linux-deb-amd64-v0.3.5/SHA256SUMS.txt)
- [対応ソース・第三者告知・依存ソース2分冊・検証記録](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.3.5)

```sh
sha256sum --ignore-missing -c SHA256SUMS.txt
sudo apt install --no-install-recommends ./folimeld_0.3.5_amd64.deb
folimeld
```

3環境で既存版からの更新・削除再導入・一般ユーザー起動・既存試験PDF/設定保持、日本語PDF表示・回転直後のサムネイル・Undoを確認しました。UbuntuではRedo・ページ移動・白紙挿入削除・日本語/空白名保存と再読込、開発依存/Python/推奨CJKフォントなしの最小chrootでのoffscreen起動も確認しました。通常デスクトップ・ARM64・他OS/将来のrolling更新は未検証です。公開後のUbuntu 24.04.4/24.04.5で、Mozc日本語変換・GIO関連付け・暗号化PDFの編集保存/再認証・画像取込保存、およびDebian 13.7での起動も追加確認しました。Debian/Kaliではこれらの追加機能を再試験していません。[追加検証記録](documentation/linux-deb-amd64-extended-verification_ja.md)を参照してください。未署名パッケージです。詳細は[日英案内](documentation/linux-deb-amd64-publication-body_ja.md)と[Release](https://github.com/tyamada/Folimeld/releases/tag/linux-deb-amd64-v0.3.5)を参照してください。

### openSUSE Tumbleweed 20261110 amd64試験版

2026年11月13日（日本時間）公開の**Folimeld 0.3.5（RPM revision1）**は、VERSION_ID=20261110の専用WSL2／WSLg Build/Testで検証した試験版です。

- [amd64 RPM](https://github.com/tyamada/Folimeld/releases/download/opensuse-tumbleweed20261110-amd64-v0.3.5/folimeld-0.3.5-1.tw20261110.x86_64.rpm)
- [SHA256SUMS.txt](https://github.com/tyamada/Folimeld/releases/download/opensuse-tumbleweed20261110-amd64-v0.3.5/SHA256SUMS.txt)
- [対応ソース・第三者告知・依存ソース資料・検証記録](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed20261110-amd64-v0.3.5)

RPMとSHA256SUMS.txtを同じフォルダへ取得し、照合後に導入します。RPMは未署名です。指定したローカルRPMだけを許可し、標準リポジトリの署名検証は維持します。

```sh
sha256sum --ignore-missing -c SHA256SUMS.txt
sudo zypper install --allow-unsigned-rpm --no-recommends ./folimeld-0.3.5-1.tw20261110.x86_64.rpm
folimeld
```

PDF編集・日本語名保存とGIO再読込・暗号化PDF・画像PDF・Mozc入力、更新・削除再導入・既存試験PDF/設定保持を確認しました。新規最小installrootでも一般ユーザーのoffscreen起動を確認しましたが、通常のローリングリポジトリから作成したchrootであり、20261110固定の独立WSLブートや最小環境のGUI/IMEは未検証です。通常デスクトップ・ファイルマネージャー操作・他スナップショット・ARM64・公開Ubuntu/Debian 0.3.4からの移行は対象外です。IBus切替コマンドの終了コードと実際の変換確認、来歴等の制約は[Release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed20261110-amd64-v0.3.5)と[KNOWN-LIMITATIONS.txt](https://github.com/tyamada/Folimeld/releases/download/opensuse-tumbleweed20261110-amd64-v0.3.5/KNOWN-LIMITATIONS.txt)を参照してください。

### openSUSE Leap 16.1 ARM64試験版

[**Leap 16.1 ARM64 RPM 0.3.5-1**](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-arm64-v0.3.5)を公開しました。一般ユーザーXorg/IceWM・SELinux Enforcingで新規導入、PDF編集・保存・日本語パス再読込・画像変換・正常終了、完全削除と同一候補再導入・文書/設定保持を確認。ARM64で410テスト成功、999ソース入力と202 AArch64実体の対応、全16添付の公開後再取得を照合済みです。実行ファイルは別出力先2件で一致しました。Google公式修正版Brotli 1.1.1を変更なしソースからビルドして2ライブラリだけ同梱し、OS側は維持します。GitHubの未署名RPM、glibc 2.40以上。実機ARM・Wayland・IME・旧版更新等は未検証。[検証・制約](documentation/opensuse-leap161-arm64-035-validation_ja.md)。

[**Tumbleweed 20261111 ARM64 RPM 0.3.5-1**](https://github.com/tyamada/Folimeld/releases/tag/opensuse-tumbleweed-arm64-v0.3.5)を公開しました。ARM64固有の導入・PDF編集/画像変換/保存・完全削除再導入と文書/設定保持を確認。SELinux Enforcing、GUI3回終了0、410テスト成功。1001ソース入力・201 AArch64実体・対応32signed SRPMと、公開後の全16添付再取得を照合済み。別出力先2件でELF一致。未署名GitHub RPM、glibc>=2.44。別スナップショット・実機ARM・Wayland・IME・旧版更新は未検証。最小デスクトップの日本語ファイル名表示にはCJKフォントが必要です。[検証・制約](documentation/opensuse-tumbleweed-arm64-035-validation_ja.md)。

[**Kali 2026.3 ARM64 DEB 0.3.5**](https://github.com/tyamada/Folimeld/releases/tag/kali-arm64-v0.3.5)を公開しました。一般ユーザーXorg/IceWMでPDF編集・画像変換・保存・完全削除再導入と文書/設定保持を確認。GUI3回終了0、410tests/69subtests成功、9skip。1011ソース入力・173AArch64実体・30対応ソースと全16添付の公開後再取得を照合。CFFIは公式ソースと動的Kali libffiから構築し、ELF・DEBは2出力先で一致。未署名GitHub DEB、glibc>=2.43。他Kali版/現在のrolling/実機/完全なデスクトップ/Wayland/IME/旧版更新は未検証。アプリ単位制限はありません。[検証・制約](documentation/kali-arm64-035-validation_ja.md)。

```bash
sudo zypper install --allow-unsigned-rpm ./folimeld-0.3.5-1.lp161.aarch64.rpm
```

### openSUSE Leap 16.1 amd64試験版

2026年11月13日（日本時間）公開の**Folimeld 0.3.5（RPM revision1）**は、openSUSE Leap 16.1の専用WSL2／WSLgで検証した試験版です。

- [amd64 RPM](https://github.com/tyamada/Folimeld/releases/download/opensuse-leap161-amd64-v0.3.5/folimeld-0.3.5-1.lp161.x86_64.rpm)
- [SHA256SUMS.txt](https://github.com/tyamada/Folimeld/releases/download/opensuse-leap161-amd64-v0.3.5/SHA256SUMS.txt)
- [対応ソース・第三者告知・依存ソース資料・検証記録](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-amd64-v0.3.5)

RPMとSHA256SUMS.txtを同じフォルダへ取得し、照合後に導入します。RPMは未署名です。指定したローカルRPMだけを許可し、標準リポジトリの署名検証は維持します。

```sh
sha256sum --ignore-missing -c SHA256SUMS.txt
sudo zypper install --allow-unsigned-rpm --no-recommends ./folimeld-0.3.5-1.lp161.x86_64.rpm
folimeld
```

PDF編集・日本語名保存とGIO再読込、暗号化PDF、画像PDF、日本語入力、更新・削除再導入、既存試験PDF/設定の保持、新規最小installrootのoffscreen起動を確認しました。通常デスクトップ・通常ファイルマネージャー操作・ARM64・Tumbleweed・公開Ubuntu/Debian 0.3.4からの移行は対象外です。最小依存試験はchroot内であり、独立WSLブートや最小環境のGUI/IMEは未検証です。合成GUI入力の失敗と再試験、wheel来歴等の制約は[Release](https://github.com/tyamada/Folimeld/releases/tag/opensuse-leap161-amd64-v0.3.5)と[KNOWN-LIMITATIONS.txt](https://github.com/tyamada/Folimeld/releases/download/opensuse-leap161-amd64-v0.3.5/KNOWN-LIMITATIONS.txt)を参照してください。

### Fedora 44 ARM64試験版

[**Fedora 44 ARM64 RPM 0.3.5-1**](https://github.com/tyamada/Folimeld/releases/tag/fedora44-arm64-v0.3.5)を公開しました。一般ユーザーXorg/Openbox・SELinux Enforcingで新規導入、主要PDF編集・保存・日本語パス再読込・画像変換・正常終了、完全削除と同一候補再導入・文書/設定保持を確認。Fedora ARM64で409テスト成功、974ソース入力・200 AArch64 ELFの出所、全16添付の公開後再取得を照合済みです。同一VMの別ビルド先で実行ファイルは一致しましたが、RPMヘッダー時刻は異なります。GitHubの未署名RPMで、glibc2.43以上が必要です。実機ARM・GNOME/Wayland・IME・旧版からの更新等は未検証。[検証・制約](documentation/fedora44-arm64-035-validation_ja.md)。

```bash
sudo dnf install ./folimeld-0.3.5-1.fc44.aarch64.rpm
```

### Fedora 44 amd64試験版

2026年11月13日（日本時間）公開の**Folimeld 0.3.5（RPM revision2）**は、Fedora 44のWSL2／WSLgで検証した試験版です。

- [amd64 RPM](https://github.com/tyamada/Folimeld/releases/download/fedora44-amd64-v0.3.5/folimeld-0.3.5-2.fc44.x86_64.rpm)
- [SHA256SUMS.txt](https://github.com/tyamada/Folimeld/releases/download/fedora44-amd64-v0.3.5/SHA256SUMS.txt)
- [対応ソース・第三者告知・依存ソース資料・検証記録](https://github.com/tyamada/Folimeld/releases/tag/fedora44-amd64-v0.3.5)

RPMとSHA256SUMS.txtを同じフォルダへダウンロードし、照合後に導入してください。RPMは未署名です。

```sh
sha256sum --ignore-missing -c SHA256SUMS.txt
sudo dnf install ./folimeld-0.3.5-2.fc44.x86_64.rpm
folimeld
```

PDF編集・日本語名での別名保存と再読込、暗号化PDF、画像からのPDF作成、日本語入力、GIO起動、更新・削除再導入を確認しています。新規の最小依存installrootではoffscreen起動と整合性を確認しました。通常デスクトップ、他ディストリビューション、ARM64、公開Ubuntu／Debian 0.3.4からの移行は未検証です。最小依存試験は独立WSLのブートや日本語GUI/IMEの確認を意味しません。詳しい確認範囲と来歴の制約はRelease本文と[KNOWN-LIMITATIONS.txt](https://github.com/tyamada/Folimeld/releases/download/fedora44-amd64-v0.3.5/KNOWN-LIMITATIONS.txt)を参照してください。既存配布物とlatestは変更していません。

### Fedora 45 ARM64試験版

[**Fedora 45 ARM64 RPM 0.3.5-1**](https://github.com/tyamada/Folimeld/releases/tag/fedora45-arm64-v0.3.5)を公開しました。一般ユーザーXorg/Openbox・SELinux Enforcingで新規導入、主要PDF編集・保存・日本語パス再読込・画像変換・正常終了、完全削除と同一候補再導入・文書/設定保持を確認。Fedora ARM64/Python3.14.10で409テスト成功、981ソース入力・200 AArch64 ELFの出所、全16添付の公開後再取得を照合済みです。同一VMの別ビルド先で実行ファイルは一致しましたが、RPMヘッダー時刻は異なります。GitHubの未署名RPMで、glibc 2.44以上が必要です。実機ARM・GNOME/Wayland・IME・旧版からの更新等は未検証。[検証・制約](documentation/fedora45-arm64-035-validation_ja.md)。

```bash
sudo dnf install ./folimeld-0.3.5-1.fc45.aarch64.rpm
```

### Fedora 45 amd64試験版

2026年11月13日（日本時間）公開の**Folimeld 0.3.5（RPM revision2）**は、Fedora 45のWSL2／WSLgで検証した試験版です。

- [amd64 RPM](https://github.com/tyamada/Folimeld/releases/download/fedora45-amd64-v0.3.5/folimeld-0.3.5-2.fc45.x86_64.rpm)
- [SHA256SUMS.txt](https://github.com/tyamada/Folimeld/releases/download/fedora45-amd64-v0.3.5/SHA256SUMS.txt)
- [対応ソース・第三者告知・依存ソース資料・検証記録](https://github.com/tyamada/Folimeld/releases/tag/fedora45-amd64-v0.3.5)

RPMとSHA256SUMS.txtを同じフォルダへダウンロードし、照合後に導入してください。RPMは未署名です。

```sh
sha256sum --ignore-missing -c SHA256SUMS.txt
sudo dnf install ./folimeld-0.3.5-2.fc45.x86_64.rpm
folimeld
```

PDF編集・日本語名での別名保存と再読込、暗号化PDF、画像からのPDF作成、日本語入力、GIO起動、更新・削除再導入を確認しています。新規の最小依存installrootではoffscreen起動と整合性を確認しました。通常デスクトップ、Fedora 44、ARM64、公開Ubuntu／Debian 0.3.4からの移行は未検証です。最小依存試験は独立WSLのブートや日本語GUI/IMEの確認を意味しません。詳しい確認範囲と来歴の制約はRelease本文と[KNOWN-LIMITATIONS.txt](https://github.com/tyamada/Folimeld/releases/download/fedora45-amd64-v0.3.5/KNOWN-LIMITATIONS.txt)を参照してください。既存配布物とlatestは変更していません。

### AlmaLinux 9 ARM64試験版

[**AlmaLinux 9.8 ARM64 RPM 0.3.5-2**](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-arm64-v0.3.5)を公開しました。一般ユーザーXorg/Mutter・SELinux Enforcingで新規導入、主要PDF編集・保存・日本語パス再読込・画像変換、完全削除と同じ候補の再導入・文書/設定保持を確認。ARM64/Python3.12.15で410テスト成功、994ソース入力・163 AArch64実体・39署名付き対応ソースRPM・全16添付の公開後再取得を照合済みです。glibc 2.34上でQt/PySide6.11.2をソースビルドし、アプリで使う5モジュールを含みます。Qt標準翻訳カタログは含まず、アプリ独自翻訳は含みます。同じQt SDKを使った2ビルド先でELF一致、RPM時刻は異なります。未署名GitHub RPM、glibc 2.34以上。受入は9.8のみで、実機ARM・GNOME/Wayland・IME・旧版更新等は未検証。[検証・制約](documentation/almalinux9-arm64-035-validation_ja.md)。

```bash
sudo dnf install ./folimeld-0.3.5-2.alma9_8.aarch64.rpm
```

### AlmaLinux 9 amd64試験版

2026年11月12日公開の**Folimeld 0.3.5（RPM revision5）**は、AlmaLinux 9.8のWSL2／WSLgで検証した試験版です。

- [amd64 RPM](https://github.com/tyamada/Folimeld/releases/download/almalinux9-amd64-v0.3.5/folimeld-0.3.5-5.alma9_8.x86_64.rpm)
- [SHA256SUMS.txt](https://github.com/tyamada/Folimeld/releases/download/almalinux9-amd64-v0.3.5/SHA256SUMS.txt)
- [対応ソース・第三者告知・依存ソース資料・検証記録](https://github.com/tyamada/Folimeld/releases/tag/almalinux9-amd64-v0.3.5)

RPMとSHA256SUMS.txtを同じフォルダへダウンロードし、照合後に導入してください。RPMは未署名です。

```sh
sha256sum --ignore-missing -c SHA256SUMS.txt
sudo dnf install ./folimeld-0.3.5-5.alma9_8.x86_64.rpm
folimeld
```

PDF編集・別名保存・再読込、日本語入力、候補間の更新、削除再導入などを確認しています。通常デスクトップ、ARM64、AlmaLinux 10、公開Ubuntu／Debian 0.3.4からの移行は未検証です。詳しい確認範囲と来歴の制約はRelease本文と[KNOWN-LIMITATIONS.txt](https://github.com/tyamada/Folimeld/releases/download/almalinux9-amd64-v0.3.5/KNOWN-LIMITATIONS.txt)を参照してください。既存Ubuntu／Debian向け0.3.4は引き続き利用できます。

### FreeBSD版のソース・パッケージ・インストール

FreeBSD 15.1 / amd64向けの **0.3.5 / パッケージ改訂1** を[GitHub Release](https://github.com/tyamada/Folimeld/releases/tag/freebsd-v0.3.5_1)で試験配布しています。FreeBSD公式パッケージではありません。導入・GUI起動・保存・削除・再導入を確認済みです。手順とハッシュは[BSD・Linux 0.3.5更新・ビルド手順書](documentation/bsd-035-release-plan_ja.md)を参照してください。

- [amd64版pkgをダウンロード](https://github.com/tyamada/Folimeld/releases/download/freebsd-v0.3.5_1/folimeld-0.3.5_1.pkg)
- [このpkgに対応するソースZIP](https://github.com/tyamada/Folimeld/releases/download/freebsd-v0.3.5_1/Folimeld-source-e550bf65ec95b968ddce59592f3ef4fd9e297a88b9e2b7364413592244a14e8a.zip)
- [SHA-256チェックサム](https://github.com/tyamada/Folimeld/releases/download/freebsd-v0.3.5_1/SHA256SUMS.txt)
- [依存ソース・wheel・ビルド記録](https://github.com/tyamada/Folimeld/releases/tag/freebsd-v0.3.5_1)

[インストール・ビルド手順](documentation/freebsd-install_ja.md)と[パッケージ検証記録](documentation/freebsd-package-verification_ja.md)を参照してください。ソースから再構築する場合は、上記の対応ソースZIPを使用してください。

GUIデスクトップが構成されたFreeBSDで、パッケージ入手後は以下をrootで実行します。Python・Qtなどの依存パッケージは公式リポジトリから導入します。

```sh
pkg install python312 py312-pyside6 py312-pillow py312-cryptography py312-psutil noto-sans-jp
pkg add ./folimeld-0.3.5_1.pkg
```

一般ユーザーで `folimeld` または `folimeld /path/to/file.pdf` を実行します。削除はrootで `pkg delete folimeld`。フォーム読み込みの不具合を修正したPyMuPDF/MuPDF 1.28.2をアプリ専用領域に同梱し、システムのPyMuPDFは置き換えません。このamd64パッケージはFreeBSD 15.1 / amd64で検証しました。[GUI検証](documentation/freebsd-gui-verification_ja.md)と[画像取り込み・保存失敗・負荷試験](documentation/freebsd-extended-verification_ja.md)の記録も参照してください。

**FreeBSD 15.1 / aarch64** 向けの **0.7.0 / パッケージ改訂1** は、[ARM64試験配布](https://github.com/tyamada/Folimeld/releases/tag/freebsd-aarch64-v0.7.0_1)から取得できます。

- [aarch64版pkg](https://github.com/tyamada/Folimeld/releases/download/freebsd-aarch64-v0.7.0_1/folimeld-0.7.0_1.pkg)
- [aarch64版の導入手順](https://github.com/tyamada/Folimeld/releases/download/freebsd-aarch64-v0.7.0_1/INSTALL_ja.txt)

リリースには対応ソースとSHA-256チェックサムも掲載しています。MacBook Air M5上のQEMU（HVF）でFreeBSD 15.1 / aarch64を起動し、Xorgデスクトップでパッケージを検証しました。

### NetBSD版のソース・パッケージ・インストール

NetBSD 11.1 / amd64向けの[パッケージ `folimeld-0.3.5.tgz`](https://github.com/tyamada/Folimeld/releases/download/netbsd-v0.3.5/folimeld-0.3.5.tgz)と[対応ソース・依存ソース・ビルド記録](https://github.com/tyamada/Folimeld/releases/tag/netbsd-v0.3.5)を試験配布しています。手順とハッシュは[BSD・Linux 0.3.5更新・ビルド手順書](documentation/bsd-035-release-plan_ja.md)を参照してください。[SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/netbsd-v0.3.5/SHA256SUMS.txt)と `sha256 -r folimeld-0.3.5.tgz` の結果を照合してください。PySide6/shiboken6とPyMuPDF/MuPDFをアプリ専用領域に同梱し、Python・Qtなどは公式パッケージに依存します。[インストール・ソースビルド手順](documentation/netbsd-install_ja.md)を参照してください。

パッケージ入手後、X11デスクトップを構成したNetBSDでrootとして実行します。

```sh
export PKG_PATH=https://cdn.netbsd.org/pub/pkgsrc/packages/NetBSD/x86_64/11.0_2026Q3/All
/usr/pkg/sbin/pkg_add ./folimeld-0.3.5.tgz
```

一般ユーザーで `/usr/pkg/bin/folimeld` または `/usr/pkg/bin/folimeld /path/to/file.pdf` を実行します。削除はrootで `/usr/pkg/sbin/pkg_delete folimeld`。このコマンド例はamd64版が対象です。aarch64版は次の専用手順を参照してください。

**NetBSD 11.1 / aarch64** 向けの **0.7.0** は、[ARM64試験配布](https://github.com/tyamada/Folimeld/releases/tag/netbsd-aarch64-v0.7.0)から取得できます。

- [aarch64版tgz](https://github.com/tyamada/Folimeld/releases/download/netbsd-aarch64-v0.7.0/folimeld-0.7.0.tgz)
- [aarch64版の導入手順](https://github.com/tyamada/Folimeld/releases/download/netbsd-aarch64-v0.7.0/INSTALL_ja.txt)

### OpenBSD版のソース・パッケージ・インストール

OpenBSD 8.0 / amd64向けの[本体パッケージ](https://github.com/tyamada/Folimeld/releases/download/openbsd-v0.3.5/folimeld-0.3.5.tgz)、[専用MuPDF依存](https://github.com/tyamada/Folimeld/releases/download/openbsd-v0.3.5/folimeld-mupdf-1.28.2.tgz)、[対応ソース・依存ソース・ビルド記録](https://github.com/tyamada/Folimeld/releases/tag/openbsd-v0.3.5)を試験配布しています。OpenBSD公式パッケージではありません。手順とハッシュは[BSD・Linux 0.3.5更新・ビルド手順書](documentation/bsd-035-release-plan_ja.md)を参照してください。

[本体の対応ソースZIP](https://github.com/tyamada/Folimeld/releases/download/openbsd-v0.3.5/Folimeld-source-e550bf65ec95b968ddce59592f3ef4fd9e297a88b9e2b7364413592244a14e8a.zip)と[SHA-256一覧](https://github.com/tyamada/Folimeld/releases/download/openbsd-v0.3.5/SHA256SUMS.txt)も取得できます。

Releaseから両パッケージ、`folimeld-80-pkg.pub`、`SHA256SUMS.txt`、`SHA256SUMS.txt.sig` を取得します。[公開鍵の照合・インストール・ソースビルド手順](documentation/openbsd-install_ja.md)に従い、一般ユーザーで署名とパッケージのSHA-256を確認してください。

```sh
signify -V -p folimeld-80-pkg.pub -m SHA256SUMS.txt -x SHA256SUMS.txt.sig
sha256 -r folimeld-0.3.5.tgz folimeld-mupdf-1.28.2.tgz
```

X11デスクトップとOpenBSD 8.0の公式パッケージ取得先を構成した環境で、rootとして実行します。Python・PySide6/Qtなどの公式依存も導入します。

```sh
install -m 644 folimeld-80-pkg.pub /etc/signify/folimeld-80-pkg.pub
pkg_add ./folimeld-mupdf-1.28.2.tgz ./folimeld-0.3.5.tgz
```

一般ユーザーで `folimeld` または `folimeld /path/to/file.pdf` を実行します。削除はrootで `pkg_delete folimeld`、専用依存も不要なら `pkg_delete folimeld-mupdf`。システムのPyMuPDFは置き換えません。上記のamd64版は1 vCPU・16 GiBのVMで検証しました。

**OpenBSD 8.0 / arm64** 向けの **0.7.0** は、[ARM64試験配布](https://github.com/tyamada/Folimeld/releases/tag/openbsd-aarch64-v0.7.0)から取得できます。本体と専用MuPDFはamd64版と同じ公開鍵で署名しています。

- [arm64版本体](https://github.com/tyamada/Folimeld/releases/download/openbsd-aarch64-v0.7.0/folimeld-0.7.0.tgz)
- [arm64版専用MuPDF](https://github.com/tyamada/Folimeld/releases/download/openbsd-aarch64-v0.7.0/folimeld-mupdf-1.28.2.tgz)
- [arm64版の署名照合と導入手順](https://github.com/tyamada/Folimeld/releases/download/openbsd-aarch64-v0.7.0/INSTALL_ja.txt)

## 基本的な使い方

「ヘルプ → 使い方」またはF1キーで、基本操作・設定・ショートカットを確認できます。ヘルプ画面を開いたままPDFを操作できます。

1. Folimeldを起動し、「ファイル」→「開く」からPDFを選択します。
2. ページをクリックして選択します。複数選択には Ctrl または Shift を使用します。
3. ツールバー、メニュー、またはドラッグ操作でページを編集します。
4. 「保存」または「名前を付けて保存」でPDFを書き出します。

パスワード付きPDFを開くと、閲覧パスワードの入力画面が表示されます。

![Password dialog](documentation/screenshots/password-dialog-macos_ja.png)

### 文書設定

「文書のプロパティ」の「詳細」タブでは、PDFバージョンとページレイアウトを変更できます。`TwoPageLeft` または `TwoPageRight` を選択した場合、必要に応じてPDFバージョンが1.5へ引き上げられます。

### 設定の保存

「設定 > 画像サイズ」からサムネイルの長辺のサイズを144 / 288 / 432 pxから選択できます（初期値288 px）。変更はすぐに反映されます。

表示言語、画像サイズ、最後に開いたフォルダーは端末内に保存されます。PDFは端末内で処理されます。

Microsoft Store版 1.0.1.0 では、応援購入を提供していません。

Linux版では「ヘルプ → 開発を応援する…」に [GitHub Sponsors](https://github.com/sponsors/tyamada) への案内を表示します。案内画面のボタンからブラウザーで支援ページを開けます。支援は任意であり、利用できる機能は支援の有無で変わりません。

Folimeld 0.3.5では、この案内をFreeBSD・NetBSD・OpenBSD、専用ランチャーから起動するmacOS Homebrew版、正規ランチャーから起動するWindows uv版にも追加しています。準備中のWindows x64 Inno Setup版でも、専用プロファイルが有効な場合に表示します。[ビルド準備と未確認事項](documentation/windows-desktop-build_ja.md)。Store版・従来のmacOSアプリ・通常のWindowsソース起動ではGitHub Sponsorsの案内を表示しません。

## TODO

- 現在配信中のStoreパッケージ版・CPUと、1.0.1.0からの更新保持・各CPU実機での受入範囲を確認する。
- Linux・BSDでは0.3.7系（FreeBSDは0.3.7_1）の試験配布を公開済みです。0.3.5系が残るOS・CPUの更新要否と、各配布物の未確認事項を整理する。OS・CPU間で検証結果を流用せず、Linux版は旧版を含めプレリリースの方針を維持する。

## 既知の問題点と制約

- Folimeld 1.0.12.0（アプリ0.7.0、x64／ARM64）はMicrosoft Storeで公開済みです。日本・米国のStore掲載ページで0.7.0（Store パッケージ 1.0.12.0）の更新内容表示を確認しました。StoreのWeb掲載には数値版・CPU一覧が表示されません。全市場への配信完了と各CPUでの導入・更新は未確認です。
- Store配信版1.0.1.0のメインウィンドウはPer-Monitor V2を確認済みです。150％・200％での表示と操作は未検証です。
- 旧開発ビルドのローカルWACKではDPI警告（TEST92）と任意検査のFAIL（TEST88）が出ました。旧DPI警告の原因と、Store認定でのTEST92・TEST88・`runFullTrust` の個別判定は未確認です。Store版1.0.1.0は提出全体として認定に合格しています。[受入記録](documentation/windows-store-acceptance_ja.md)

## 開発・コントリビューション

ソースからの実行、テスト、各OS向けパッケージの作成方法は [DEVELOPMENT_ja.md](DEVELOPMENT_ja.md) を参照してください。不具合報告や提案は [Issues](https://github.com/tyamada/Folimeld/issues) で受け付けています。

変更履歴は [CHANGELOG_ja.md](CHANGELOG_ja.md) にまとめています。

## ライセンス

Folimeld は [GNU Affero General Public License v3.0](LICENSE) で公開されています。

PySide6、PyMuPDFなどの第三者ライブラリには、それぞれのライセンスが適用されます。

ライセンス全文と第三者の告知は「ヘルプ → ライセンス」で閲覧できます。
配布時の確認事項は [ライセンスと配布](documentation/license-distribution_ja.md) を参照してください。
