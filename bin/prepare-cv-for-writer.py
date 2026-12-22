"""Preserve Word's spacing in the temporary LibreOffice export copy."""

from html import unescape
from pathlib import Path
import re
import sys
from unicodedata import east_asian_width
from zipfile import ZipFile


RUN = re.compile(rb"<w:r(?:\s[^>]*)?>.*?</w:r>", re.DOTALL)
TEXT = re.compile(rb"<w:t(?:\s[^>]*)?>(.*?)</w:t>", re.DOTALL)
FONT_HINT = re.compile(rb'(<w:rFonts\b[^>]*?) w:hint="eastAsia"')


def normalize_font_hint(match: re.Match[bytes]) -> bytes:
    run = match[0]
    if not FONT_HINT.search(run):
        return run

    text = unescape(b"".join(TEXT.findall(run)).decode("utf-8"))
    if not re.search(r"[A-Za-z]", text):
        return run
    if any(east_asian_width(char) in {"W", "F", "H"} for char in text):
        return run

    # Writer applies the East Asian font metrics to spaces in these runs.
    return FONT_HINT.sub(rb"\1", run)


if __name__ == "__main__":
    source, destination = map(Path, sys.argv[1:])
    with ZipFile(source) as original, ZipFile(destination, "w") as copy:
        for entry in original.infolist():
            data = original.read(entry)
            if entry.filename == "word/document.xml":
                data = RUN.sub(normalize_font_hint, data)
            copy.writestr(entry, data)
