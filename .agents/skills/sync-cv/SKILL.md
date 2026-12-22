---
name: sync-cv
description: Keep this site's web CV, OneDrive Word source, and downloadable PDF in sync when editing CV content or refreshing the CV download.
---

# Sync the CV

- Edit `_data/cv.yml` for the web CV. The OneDrive `.docx` is the editable source for the PDF and has its own layout. Apply the same factual changes to both, preserving each format's wording and structure where possible.
- Find the OneDrive source with `git config --local --get cv.sourceDocx`. Set this local Git value to the absolute WSL path on a new computer. The OneDrive PDF uses the same stem as the DOCX. The tracked download is `assets/pdf/Yuan_Zhang_CV.pdf`.
- Work on a temporary DOCX copy. Keep its existing formatting, links, and styles. Check that the source still matches the original copy before replacing it, so a concurrent Word or OneDrive edit is preserved.
- Export the edited copy with desktop Word from WSL. Pass the staged DOCX and PDF paths to `bin/export-cv`.

```bash
bin/export-cv "$staged_docx" "$staged_pdf"
```

- If Word automation times out or desktop Word is unavailable, export with LibreOffice for Windows as a backup.

```bash
bin/export-cv --libreoffice "$staged_docx" "$staged_pdf"
```

- Inspect the draft PDF with `pdftotext`, check its links, and compare the page count and layout with the current PDF. The LibreOffice helper corrects extra word spacing in the temporary export copy. Compare line wrapping and page breaks on both pages before replacing the files.
- With the source closed in Word, replace the OneDrive DOCX and sibling PDF with the checked drafts. Copy that same PDF to `assets/pdf/Yuan_Zhang_CV.pdf` and verify the two PDFs are byte-identical. Keep the DOCX and the OneDrive path out of Git.
- Desktop Word’s manual PDF export can also use the staged DOCX. If the source or both exporters are unavailable, report which copies remain out of sync.
