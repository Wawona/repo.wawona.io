#!/usr/bin/env python3
"""Regression controls for the Sileo-only human catalog gate."""
import importlib.util
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("package_gate", ROOT / "scripts/check-packages.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

files = (
    "index.html", "404.html", "setup.sh", "search/index.html", "search/catalog.js",
    "search/opensearch.xml", "search/opensearch-wasm.xml", "search/opensearch-deb.xml",
    "deb/index.html", "jailbreak/index.html", "termux/index.html", "wasm/index.html",
    "wasm/v1/index.json", "images/logo/cydia.png", "images/logo/irisin.png",
)
controls = (
    ("search/index.html", 'data-channel="deb"', 'data-channel="wasm"'),
    ("search/catalog.js", "const SILEO_ONLY = true;", "const SILEO_ONLY = false;"),
    ("wasm/index.html", "0;url=/search/", "0;url=/search/?channel=wasm"),
    ("404.html", "Wasm and Termux catalogs are retired", '<a href="/termux/">Termux</a>'),
    ("search/opensearch-wasm.xml", "/search/?query", "/search/?channel=wasm&amp;query"),
    ("setup.sh", "Termux / Android is not supported", "Termux supported"),
)
with tempfile.TemporaryDirectory() as temp:
    gate.ROOT = Path(temp)
    for file in files:
        dest = gate.ROOT / file
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / file, dest)
    assert not gate.check_search_pages(), gate.check_search_pages()
    for file, good, bad in controls:
        dest = gate.ROOT / file
        original = dest.read_text(encoding="utf-8")
        assert good in original, file
        dest.write_text(original.replace(good, bad, 1), encoding="utf-8")
        assert gate.check_search_pages(), f"Gate accepted regression: {file}"
        dest.write_text(original, encoding="utf-8")
print(f"Verified healthy catalog and {len(controls)} rejected regressions.")
