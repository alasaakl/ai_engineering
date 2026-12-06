"""Extract page texts from papers/papers.zip to papers/text/<number>.json."""
import io
import json
import logging
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from pypdf import PdfReader

OUT = Path("papers/text")


def extract(name: str) -> tuple[str, int, int, str]:
    logging.getLogger("pypdf").setLevel(logging.CRITICAL)
    out = OUT / f"{Path(name).name[:3]}.json"
    error = ""
    if not out.exists():
        pages = []
        try:
            with zipfile.ZipFile("papers/papers.zip") as z:
                for page in PdfReader(io.BytesIO(z.read(name))).pages:
                    pages.append(page.extract_text())
        except Exception as e:
            error = f"{type(e).__name__}: {e}"[:100]
        text = json.dumps({"file": Path(name).name, "error": error, "pages": pages})
        out.write_text(text.encode("utf-8", "replace").decode(), encoding="utf-8")
    data = json.loads(out.read_text(encoding="utf-8"))
    return data["file"], len(data["pages"]), sum(map(len, data["pages"])), data["error"]


def main() -> None:
    OUT.mkdir(exist_ok=True)
    with zipfile.ZipFile("papers/papers.zip") as z:
        names = sorted(n for n in z.namelist() if n.endswith(".pdf"))
    with ProcessPoolExecutor(6) as pool:
        rows = list(pool.map(extract, names))
    print(len(rows), "papers,", sum(r[1] for r in rows), "pages")
    for file, pages, chars, error in rows:
        if error or chars < 500 * max(pages, 1):
            print(f"CHECK {file}: {pages} pages, {chars} chars {error}")


if __name__ == "__main__":
    main()
