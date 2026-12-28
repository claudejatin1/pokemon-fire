#!/usr/bin/env python3
"""Pack src/page.html, the cheat patch and the emulator into one index.html.

Usage: python3 build.py
"""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
EJS = ROOT / "vendor" / "emulatorjs"

# Same files, in the same order, as the emulator's own loader.js.
SCRIPTS = [
    "emulator.js", "nipplejs.js", "shaders.js", "storage.js",
    "gamepad.js", "GameManager.js", "socket.io.min.js", "compression.js",
]


def main():
    assets = {
        "patch": (ROOT / "patch" / "firered-cheats.ups").read_bytes(),
        "loader.js": (EJS / "loader.js").read_bytes(),
        "emulator.min.js": b"\n;\n".join((EJS / "src" / s).read_bytes() for s in SCRIPTS),
        "emulator.min.css": (EJS / "emulator.css").read_bytes(),
        "extract7z.js": (EJS / "compression" / "extract7z.js").read_bytes(),
        "mgba-legacy-wasm.data": (EJS / "cores" / "mgba-legacy-wasm.data").read_bytes(),
    }
    tags = "\n".join(
        f'<script type="text/plain" data-asset="{name}">{base64.b64encode(data).decode()}</script>'
        for name, data in assets.items()
    )
    page = (ROOT / "src" / "page.html").read_text(encoding="utf-8")
    marker = "<!-- ASSETS -->"
    assert page.count(marker) == 1, "src/page.html needs exactly one ASSETS marker"
    out = ROOT / "index.html"
    out.write_text(page.replace(marker, tags), encoding="utf-8")
    print(f"{out.name}: {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
