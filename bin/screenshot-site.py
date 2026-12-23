# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright==1.66.1"]
# ///

"""Capture a page from the local Jekyll preview."""

import argparse
from contextlib import suppress
import os
from pathlib import Path
import re
from shutil import which
from tempfile import mkdtemp
from urllib.parse import urlsplit

from playwright.sync_api import Error, TimeoutError, sync_playwright


VIEWPORTS = {
    "desktop": {"width": 1280, "height": 900},
    "mobile": {"width": 390, "height": 844},
}


def main():
    port = os.environ.get("JEKYLL_PORT", "8081")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default="/", help="Site route")
    parser.add_argument("--base-url", default=f"http://127.0.0.1:{port}")
    parser.add_argument(
        "--viewport", choices=("desktop", "mobile", "both"), default="both",
        help="Capture desktop, mobile, or both (default: both)",
    )
    parser.add_argument(
        "--output-dir", type=Path, help="PNG folder (default: temp folder)",
    )
    capture = parser.add_mutually_exclusive_group()
    capture.add_argument("--selector", help="Capture one matching element")
    capture.add_argument("--full-page", action="store_true")
    args = parser.parse_args()

    url = f"{args.base_url.rstrip('/')}/{args.path.lstrip('/')}"
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", urlsplit(url).path).strip("-")
    slug = slug or "home"
    viewports = VIEWPORTS if args.viewport == "both" else (args.viewport,)
    output_dir = args.output_dir or Path(mkdtemp(prefix="site-screenshots-"))
    output_dir = output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    chrome = (
        which("google-chrome")
        or which("chromium")
        or which("chromium-browser")
    )

    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=chrome)
            for viewport in viewports:
                mobile = viewport == "mobile"
                page = browser.new_page(
                    viewport=VIEWPORTS[viewport],
                    is_mobile=mobile,
                    has_touch=mobile,
                )
                response = page.goto(url, wait_until="domcontentloaded")
                if response and not response.ok:
                    parser.exit(1, f"HTTP {response.status} for {url}\n")
                with suppress(TimeoutError):
                    page.wait_for_load_state("load", timeout=5000)

                path = output_dir / f"{slug}-{viewport}.png"
                options = {"path": path, "animations": "disabled"}
                if args.selector:
                    page.locator(args.selector).screenshot(**options)
                else:
                    page.screenshot(full_page=args.full_page, **options)
                print(path)
                page.close()
            browser.close()
    except Error as error:
        parser.exit(1, f"Could not capture {url}\n{error}\n")


if __name__ == "__main__":
    main()
