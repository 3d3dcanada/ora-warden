"""What we say about ORA Warden must stay true: it is a seat belt, not a sandbox."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAID = ["README.md", "manifest.json", "pyproject.toml", "server.json", "docs/LISTINGS.md", "ora_warden/server.py"]


def test_no_promise_the_broker_does_not_keep():
    for name in SAID:
        text = (ROOT / name).read_text(encoding="utf-8")
        for claim in ("can't delete", "cannot delete", "without your yes", "Nothing leaves the box", "exfiltration are blocked"):
            assert claim not in text, f"{name}: {claim!r} is not true"


def test_the_limits_are_where_a_buyer_reads_first():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert readme.index("### What it does not do") < readme.index("## Install")
    assert "not a sandbox" in json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))["long_description"]


def test_every_install_line_works_without_pypi():
    for name in ["README.md", "examples/codex-config.toml"]:
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "pipx install ora-warden" not in text
        assert 'args = ["ora-warden"]' not in text and '"args": ["ora-warden"]' not in text
