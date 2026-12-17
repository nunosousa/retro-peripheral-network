"""Audit local links and GitHub-style heading anchors in the review baseline."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[3]
DOCS = [ROOT / "README.md"] + [
    ROOT / "docs" / f"{name}.md"
    for name in ("SRS", "ICD", "SAD", "PS", "AFS", "HLP", "REVIEW-PROCESS")
]


def headings(text):
    seen = set()
    for heading in re.findall(r"^#{1,6} +(.+)", text, re.M):
        slug = re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
        key, index = slug, 0
        while key in seen:
            index += 1
            key = f"{slug}-{index}"
        seen.add(key)
    return seen | set(re.findall(r'<a\s+(?:id|name)="([^"]+)"', text))


if __name__ == "__main__":
    count = errors = 0
    for doc in DOCS:
        for line, text in enumerate(doc.read_text().splitlines(), 1):
            targets = re.findall(r"\[[^\]]+\]\(([^ )]+)\)", text)
            targets += re.findall(r'\b(?:src|srcset)="([^"]+)"', text)
            for target in targets:
                url = urlsplit(target)
                if url.scheme or url.netloc:
                    continue
                count += 1
                path = (doc.parent / unquote(url.path)).resolve() if url.path else doc
                if not path.exists() or (
                    url.fragment and path.suffix == ".md"
                    and unquote(url.fragment) not in headings(path.read_text())
                ):
                    print(f"{doc.relative_to(ROOT)}:{line}: {target}")
                    errors += 1
    print(f"{count} local targets; {errors} failures")
    raise SystemExit(bool(errors))
