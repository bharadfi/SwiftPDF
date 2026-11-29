<div align="center">

<img src="assets/brand/swift-logo.png" alt="SwiftPDF" width="150">

# SwiftPDF

### The fast, private PDF workbench for Windows and Linux.

Read, edit, sign, fill, organise, OCR, redact and protect PDFs. Everything runs on your own computer.
No account. No telemetry. No cloud.

<br>

[![Download for Windows](https://img.shields.io/badge/Download-Windows%20x64-e85a1c?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/bharadfi/SwiftPDF/releases/latest)
[![Download for Linux](https://img.shields.io/badge/Download-Linux%20x64-c2284a?style=for-the-badge&logo=linux&logoColor=white)](https://github.com/bharadfi/SwiftPDF/releases/latest)

![Version](https://img.shields.io/badge/version-0.22.0-e85a1c?style=flat-square)
![Written in Rust](https://img.shields.io/badge/written%20in-Rust-b7410e?style=flat-square&logo=rust&logoColor=white)
![License](https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-2e7d32?style=flat-square)
![Privacy](https://img.shields.io/badge/no%20account-no%20telemetry-1f2937?style=flat-square)

<br>

<img src="docs/images/swiftpdf-viewer.png" alt="SwiftPDF showing a report, with one bar for the title and tabs" width="92%">

</div>

<br>

## Why SwiftPDF

<table>
<tr>
<td width="33%" valign="top">

### ⚡ Fast
A native Rust application. It opens instantly, scrolls smoothly through big files and never waits on a server.

</td>
<td width="33%" valign="top">

### 🔒 Private
Your documents never leave your PC. There is no account, no tracking and no cloud processing. The only network request is the optional check for a newer release.

</td>
<td width="33%" valign="top">

### 🧰 Complete
View, annotate, fill forms, sign, combine, split, OCR, redact, compare, compress and print, all in one app.

</td>
</tr>
<tr>
<td valign="top">

### ✍️ Clear signatures
Signature checks show a round, see-through badge behind the signer's text, so you can still read it. Trust a signer in one click, and take it back just as easily.

</td>
<td valign="top">

### 🪟 One clean bar
Title bar and tabs share a single row, so more of your window shows the page.

</td>
<td valign="top">

### 🤖 Scriptable
A command-line tool, `pdfcraft-cli`, runs PDF jobs with no window, for batches, scripts and AI assistants.

</td>
</tr>
</table>

<br>

## A look inside

<table>
<tr>
<td width="50%"><img src="docs/images/swiftpdf-dark.png" alt="Dark theme"><br><sub><b>Dark theme</b> that follows your system.</sub></td>
<td width="50%"><img src="docs/images/swiftpdf-organize.png" alt="Organize pages"><br><sub><b>Organise pages</b> with a visual page grid.</sub></td>
</tr>
<tr>
<td colspan="2"><img src="docs/images/swiftpdf-home.png" alt="Home screen"><br><sub><b>Home</b> with your recommended tools, pinned folders and recent files.</sub></td>
</tr>
</table>

<br>

## What you can do

| | |
|---|---|
| **Read & annotate** | Fast viewing, search, bookmarks, layers, comments, highlights, stamps, two-page and read modes |
| **Edit** | Edit text and images, insert, delete, rotate, move and crop pages, headers, footers, watermarks, Bates numbers |
| **Forms** | Fill forms, detect fields, prepare new forms, JavaScript in forms |
| **Sign** | Digital signatures with clear validity badges, certificates, trusted signers, optional use of the roots Windows trusts |
| **Convert & create** | Create PDFs from files, images, a clipboard or straight from a scanner; export to images, text, Word and more |
| **Scan & OCR** | Recognise text in scans with built-in offline models |
| **Protect** | Passwords, permissions, redaction, hidden-information removal |
| **Organise** | Combine, split, extract, reorder, compress and optimise |
| **Listen** | **Read Out Loud** reads a page, or the rest of the document, with your system voice |
| **Windows extras** | Page previews for PDFs in File Explorer, a SwiftPDF icon for your PDF files, a choice of install folder |

<br>

## Download

Get the newest installers from the **[Releases page](https://github.com/bharadfi/SwiftPDF/releases/latest)**.

<details>
<summary><b>🪟 Windows (x64)</b></summary>

1. Download `swiftpdf-<version>-windows-x64.msi`.
2. Run it and pick where to install (for you only, or for everyone on the PC).
3. Windows may say **Unknown publisher**. The installer is signed with the author's own certificate, not one from a public authority. Check the SHA-256 shown in the release notes against the file, then choose *More info* and *Run anyway*.

</details>

<details>
<summary><b>🐧 Linux (x64): Ubuntu, Zorin OS, Debian, Mint and relatives</b></summary>

**`.deb` package** (recommended for Zorin OS and Ubuntu):

```bash
sudo apt install ./swiftpdf-<version>-linux-x86_64.deb
```

**AppImage** (any distribution, no install):

```bash
chmod +x swiftpdf-<version>-linux-x86_64.AppImage
./swiftpdf-<version>-linux-x86_64.AppImage
```

A plain `.tar.gz` and a command-line-only `swiftpdf-cli-…tar.gz` are in each release too.

</details>

<details>
<summary><b>⌨️ Command line</b></summary>

The installers include `pdfcraft-cli`:

```bash
pdfcraft-cli info report.pdf
pdfcraft-cli text report.pdf --page 1
pdfcraft-cli combine a.pdf b.pdf --out joined.pdf
pdfcraft-cli batch folder --steps convert,ocr,optimize --out-dir done
pdfcraft-cli --help
```

It can also run as an MCP server for AI assistants (`pdfcraft-cli mcp`), restricted to folders you choose.

</details>

<br>

## Staying up to date

*Help ▸ Check for updates* looks at this project's own [releases](https://github.com/bharadfi/SwiftPDF/releases) and offers a newer version. SwiftPDF asks GitHub for the newest release when it starts, and sends no personal data; turn this off in *Preferences* if you like.

<br>

## Build it yourself

```bash
git clone https://github.com/bharadfi/SwiftPDF.git
cd SwiftPDF
cargo build --release -p pdfcraft -p pdfcraft-cli
```

For the full set of fonts and translations, and for the installers, see [docs/swiftpdf.md](docs/swiftpdf.md).

<br>

## About

SwiftPDF is made by **FBH**. It is built on the open-source [PdfCraft](https://github.com/storytold/pdfcraft) project (version 0.22.0), whose MIT and Apache-2.0 licences and copyright notices are kept in [NOTICE](NOTICE), [LICENSE-MIT](LICENSE-MIT) and [LICENSE-APACHE](LICENSE-APACHE). Third-party fonts, icons and libraries and their licences are listed in [ATTRIBUTION.md](ATTRIBUTION.md).

SwiftPDF is released under **MIT OR Apache-2.0**.

<div align="center">
<br>
<sub>Made by FBH · Fast · Private · Open source</sub>
</div>
