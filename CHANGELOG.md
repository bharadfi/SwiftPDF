# Changelog

## 0.23.2 (2026-12-03)

SwiftPDF updated to PdfCraft 0.23.2, keeping every SwiftPDF change (name and logo, one top row, signature badges and
captions, Read Out Loud, scanner, Explorer thumbnails and file icon).

### New from PdfCraft 0.23
- Rulers along the page area (View > Rulers).
- Custom and Unicode fonts for text you add to a PDF.
- A suggested outline: SwiftPDF proposes bookmarks from a document's headings for you to review.
- Printer's marks and bleed on printed sheets.
- Better accessibility tools: running headers and footers are marked as artifacts, and heading detection is stricter.
- Tab groups: drag tabs into groups, pin them, and split panes.
- F11 fills the screen and keeps the menu bar and panels; the current mode tab reopens its closed tool panel.
- Many fixes: keyboard focus between form fields, selection actions after highlighting, page thumbnails refreshing in
  Organize, form flattening, and a refused in-place save telling you to use Save As.
- The installer no longer runs a PowerShell action that Windows Defender blocked.

### Changed
- Settings, recovery and window handling now use PdfCraft's shared framework. Preferences are read from your SwiftPDF
  0.22 settings the first time you start.
- The About window no longer shows the logo (the framework only draws SVG pictures).
- Scanned pages each open their own "create a PDF from images" step; "Scan another page" is gone for now.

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
