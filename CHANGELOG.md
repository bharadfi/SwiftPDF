# Changelog

## 0.22.0 (2026-11-29)

First release of **SwiftPDF** by FBH, built on PdfCraft 0.22.0.

### Added
- New name and logo; developer shown as FBH.
- Windows x64 installer (MSI) and Linux x64 packages (`.deb`, AppImage, `.tar.gz`, and a command-line-only tarball).
- The `pdfcraft-cli` command-line tool in the installers.
- Help > Check for updates and a start-up check, pointed at this project's own releases.
- One top row: the title bar and tabs are merged.
- Signature checks with a round, see-through badge behind the signer's text; *Document certified by NAME <email>.*; Remove from trusted certificates; optional trust of the roots Windows trusts.
- Explorer page previews for PDFs and a SwiftPDF icon for PDF files (Windows).
- Read Out Loud (View menu), scanning from a scanner, an autosave interval setting.

### Removed
- Discord and community links, the ArtCraft card and marks, and the contributors list in About.
- macOS, FreeBSD, Flatpak and Windows ARM packaging.

### Notes
- Translations come from PdfCraft's separate catalogs. Sentences that now say "SwiftPDF" appear in English in other languages until they are translated.
- The installer is signed with the author's own certificate, so Windows shows "Unknown publisher".
- Not exercised in the real app on this build: removing a trusted certificate, the certified-caption wording, Read Out Loud and the scanner. Linux packages were installed and run only under WSL, not on a desktop.
