"""Checks for the showcase repository: README links, images, diagrams, privacy.

Standard library only. Run with:  python -m unittest discover -s tests -v
Set CHECK_EXTERNAL_LINKS=1 to also request every external URL in the READMEs.
"""

import os
import re
import unittest
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = [ROOT / "README.md", ROOT / "README.fr.md"]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
MAX_IMAGE_BYTES = 1_000_000

# Files that are published as part of the showcase (git-tracked text files).
TEXT_SUFFIXES = {".md", ".svg", ".yml", ".yaml", ".py", ".json", ".txt"}


def links(path):
    return LINK_RE.findall(path.read_text(encoding="utf-8"))


def text_files():
    # .claude/ holds review-session settings that never reach main.
    skip = {".git", ".claude"}
    for p in ROOT.rglob("*"):
        if p.is_file() and p.suffix in TEXT_SUFFIXES and not skip & set(p.parts):
            yield p


class ReadmeTests(unittest.TestCase):
    def test_local_links_resolve(self):
        for readme in READMES:
            for target in links(readme):
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                with self.subTest(readme=readme.name, target=target):
                    self.assertTrue((ROOT / target.split("#")[0]).is_file())

    def test_both_languages_have_same_structure(self):
        def headings(p):
            return len(re.findall(r"^#{1,6} ", p.read_text(encoding="utf-8"), re.M))

        def images(p):
            return sorted(t for t in links(p) if t.startswith("docs/"))

        en, fr = READMES
        self.assertEqual(headings(en), headings(fr))
        self.assertEqual(images(en), images(fr))

    def test_both_languages_state_the_same_figures(self):
        def figures(p):
            text = re.sub(r"\([^)]*\)|`[^`]*`", "", p.read_text(encoding="utf-8"))
            return sorted(re.findall(r"\b\d+\b", text))

        en, fr = READMES
        self.assertEqual(figures(en), figures(fr))

    def test_language_switch_links(self):
        self.assertIn("(README.fr.md)", READMES[0].read_text(encoding="utf-8"))
        self.assertIn("(README.md)", READMES[1].read_text(encoding="utf-8"))

    def test_images_have_alt_text(self):
        for readme in READMES:
            text = readme.read_text(encoding="utf-8")
            for alt in re.findall(r"!\[([^\]]*)\]\(docs/", text):
                self.assertGreater(len(alt.strip()), 10, readme.name)


class AssetTests(unittest.TestCase):
    def test_svg_diagrams_are_valid_and_titled(self):
        for svg in (ROOT / "docs").glob("*.svg"):
            with self.subTest(svg=svg.name):
                root = ET.parse(svg).getroot()
                ns = "{http://www.w3.org/2000/svg}"
                self.assertEqual(root.tag, ns + "svg")
                self.assertIsNotNone(root.find(ns + "title"))

    def test_webp_previews_are_valid_and_light(self):
        webps = list((ROOT / "docs").glob("*.webp"))
        self.assertTrue(webps)
        for img in webps:
            with self.subTest(img=img.name):
                head = img.read_bytes()[:12]
                self.assertEqual(head[:4], b"RIFF")
                self.assertEqual(head[8:12], b"WEBP")
                self.assertLess(img.stat().st_size, MAX_IMAGE_BYTES)


class PrivacyTests(unittest.TestCase):
    PATTERNS = {
        "e-mail address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
        "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
        "local path": re.compile(r"(/home/\w|/Users/\w|[A-Z]:\\\\Users)"),
        "secret-like token": re.compile(
            r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|"
            r"-----BEGIN [A-Z ]*PRIVATE KEY-----)"
        ),
    }

    def test_no_private_data_in_published_files(self):
        for path in text_files():
            if path.name == "test_repo.py":
                continue
            content = path.read_text(encoding="utf-8", errors="replace")
            for label, pattern in self.PATTERNS.items():
                with self.subTest(file=str(path.relative_to(ROOT)), check=label):
                    self.assertIsNone(pattern.search(content))


@unittest.skipUnless(os.environ.get("CHECK_EXTERNAL_LINKS"), "network check disabled")
class ExternalLinkTests(unittest.TestCase):
    # LinkedIn answers 999 to non-browser clients; it is reported, not failed.
    UNVERIFIABLE = ("linkedin.com",)

    def test_external_links_answer(self):
        urls = sorted({u for r in READMES for u in links(r) if u.startswith("http")})
        self.assertTrue(urls)
        for url in urls:
            if any(host in url for host in self.UNVERIFIABLE):
                continue
            with self.subTest(url=url):
                req = urllib.request.Request(url, headers={"User-Agent": "link-check"})
                with urllib.request.urlopen(req, timeout=20) as resp:
                    self.assertLess(resp.status, 400)


if __name__ == "__main__":
    unittest.main()
