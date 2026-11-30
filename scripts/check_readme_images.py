"""Check that image URLs in the READMEs are reachable."""
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
README_FILES = ("README.md", "README_nexusmods.bbcode")
MARKDOWN_DEFINITION_RE = re.compile(
    r"^\s{0,3}\[([^\]]+)\]:\s*(?:<([^>]+)>|(\S+))", re.MULTILINE
)
MARKDOWN_IMAGE_RE = re.compile(r"!\[([^\]]*)\](?:\[([^\]]*)\])?")
MARKDOWN_INLINE_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s)]+))")
BBCODE_IMAGE_RE = re.compile(r"\[img\](.*?)\[/img\]", re.IGNORECASE | re.DOTALL)


def markdown_image_urls(content: str, file_path: Path) -> list[str]:
    definitions = {}
    for match in MARKDOWN_DEFINITION_RE.finditer(content):
        label = " ".join(match.group(1).lower().split())
        definitions[label] = match.group(2) or match.group(3)

    urls = []
    for match in MARKDOWN_INLINE_IMAGE_RE.finditer(content):
        urls.append(match.group(1) or match.group(2))

    for match in MARKDOWN_IMAGE_RE.finditer(content):
        following_text = content[match.end():]
        if following_text.startswith("("):
            continue

        alt_text, reference = match.groups()
        label = " ".join((reference or alt_text).lower().split())
        if label not in definitions:
            raise ValueError(f"{file_path}: image reference '{label}' has no URL definition")
        urls.append(definitions[label])

    return urls


def image_urls(file_path: Path) -> list[str]:
    content = file_path.read_text(encoding="utf-8")
    if file_path.suffix.lower() == ".bbcode":
        return [match.group(1).strip() for match in BBCODE_IMAGE_RE.finditer(content)]
    return markdown_image_urls(content, file_path)


def check_url(url: str) -> None:
    parsed_url = urllib.parse.urlparse(url)
    if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
        raise ValueError("image URL must be an absolute HTTP(S) URL")

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "SaveFileManagerMod-README-image-check"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        if response.status >= 400:
            raise ValueError(f"HTTP {response.status}")
        response.read(1)


def main() -> int:
    urls_by_file = {}
    has_errors = False

    for file_name in README_FILES:
        file_path = ROOT_DIR / file_name
        try:
            urls = image_urls(file_path)
        except (OSError, ValueError) as error:
            print(f"Error: {error}")
            has_errors = True
            continue

        if not urls:
            print(f"Error: no image URLs found in {file_name}")
            has_errors = True
            continue

        for url in urls:
            urls_by_file.setdefault(url, []).append(file_name)

    for url, file_names in urls_by_file.items():
        for attempt in range(3):
            try:
                check_url(url)
                print(f"OK: {url} ({', '.join(file_names)})")
                break
            except (OSError, urllib.error.URLError, ValueError) as error:
                if attempt < 2:
                    time.sleep(attempt + 1)
                else:
                    print(f"Error: {url} ({', '.join(file_names)}): {error}")
                    has_errors = True

    if has_errors:
        return 1

    print(f"All {len(urls_by_file)} image URLs are reachable.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
