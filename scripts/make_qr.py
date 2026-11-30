"""QR code with the site address for the closing slide: docs/figures/qr_site.png.

Uses the npm package qrcode (pinned) through npx, the same way the deck is exported with marp-cli.
Behind a corporate proxy, set NODE_OPTIONS=--use-system-ca first.
"""
import shutil
import subprocess
from pathlib import Path

URL = "https://wojciechma.github.io/kolmogorov-1965/"
OUT = Path(__file__).resolve().parents[1] / "docs" / "figures" / "qr_site.png"


def main():
    npx = shutil.which("npx")
    if npx is None:
        raise SystemExit("npx not found: install Node.js")
    subprocess.run([npx, "--yes", "qrcode@1.5.4", "-e", "M", "-w", "600", "-q", "4", "-o", str(OUT), URL],
                   check=True)
    print(OUT)


if __name__ == "__main__":
    main()
