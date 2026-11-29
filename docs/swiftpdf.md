# SwiftPDF: what differs from PdfCraft

SwiftPDF is built from the PdfCraft 0.22.0 source and keeps its MIT OR Apache-2.0 licences and
copyright notices (see `NOTICE`). Internal crate names stay `pdfcraft-*`; only what a person or the
operating system sees changed. This page lists the differences so they can be re-applied to a newer
PdfCraft release.

## Changed

- **Name, logo and developer:** SwiftPDF, by FBH. The logo and every icon come from
  `assets/brand/swift-logo-source.jpg` (`assets/brand/make-icons.py`). The program is `swiftpdf` /
  `swiftpdf.exe`; settings live in `SwiftPdf` and `SwiftPdfData` folders, so nothing is shared with PdfCraft.
- **One bar instead of two (Windows).** The system title bar is gone: Home, tabs, Open, the
  theme/help/settings buttons and flat Windows caption buttons share one row. Preferences > Use system
  title bar and `PDFCRAFT_TITLEBAR=system` give the system frame back.
- **Signatures, on top of PdfCraft's status layers:** a round, translucent badge behind the tick, question
  mark or cross so the signer's text stays readable; *Document certified by NAME <email>.* for a verifying
  certification signature; Remove from trusted certificates; the signer's email read from the certificate's
  alternative name; optional trust of the roots Windows trusts (Preferences, off by default).
- **Explorer thumbnails and file icon:** `crates/thumbs` (a COM thumbnail handler) asks
  `swiftpdf.exe --thumbnail` for page 1; password-protected files get the SwiftPDF tile; PDF files use
  the SwiftPDF tile as their icon.
- **Read Out Loud** (View menu), **scanning** from a scanner (File > Create > PDF from a scanner), and an
  **autosave interval** in Preferences.
- **Update check:** Help > Check for updates and the start-up check look at this project's own GitHub
  releases (`UPDATE_APP` in `crates/ui-egui/src/lib.rs`); release assets are named
  `swiftpdf-<version>-<platform>-<arch>.<ext>`.
- **Installers:** a Windows x64 MSI and Linux x64 `.deb`, AppImage and tarball. Both include the
  command-line tool `pdfcraft-cli`.
- **Release plumbing** is this project's own; PdfCraft's continuous-integration workflows, which call its
  organisation's shared actions, are not carried over.

## Removed

| What | Where it was |
|---|---|
| Discord button and command | tab strip (`chrome.rs`), `help.discord` |
| The ArtCraft community card on Home and the ArtCraft marks and buttons in About | `home.rs`, `widgets.rs`, `dialogs.rs` |
| Help entries for PdfCraft's web page, GitHub and the ArtCraft website | `menus.rs`, `commands.rs` |
| The contributors list in About | `contributors/` is empty |
| The red PdfCraft icon artwork | `assets/app-icon/` |
| macOS, FreeBSD and Flatpak packaging; Windows ARM packaging; the portable zip | `packaging/` |

## Translations

PdfCraft's interface translations live in the separate craft-i18n repository (pinned in
`craft-i18n.rev`). Strings that were renamed to SwiftPDF are not in those catalogs, so they appear in English
in other languages.

## Build

- Windows: `packaging/windows/package.ps1 -Arch x64` (WiX v5; needs `CRAFT_FONTS_DIR`, `CRAFT_I18N_DIR`).
- Linux: `packaging/linux/package.sh --formats "deb appimage tar cli"` (needs `nfpm` for the `.deb`).
- The craft-fonts set must be embedded (`CRAFT_FONTS_DIR=<checkout>`, `CRAFT_FONTS_REQUIRED=1`) or text in
  Japanese, Chinese, Korean, Arabic, Hebrew, Thai, Devanagari and Georgian breaks.
