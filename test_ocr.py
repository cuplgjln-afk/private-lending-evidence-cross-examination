import re
import unittest
from search_ocr import SOURCE, matches


class OcrTests(unittest.TestCase):
    lines = SOURCE.read_text(encoding="utf-8").splitlines()

    def test_batches_and_pages(self):
        pages = list(matches(self.lines, "### 质证要点表第"))
        self.assertEqual([(b, p) for _, b, p, _ in pages],
                         [(f"第{i}批资料", f"质证要点表第{j}页")
                          for i in "一二三" for j in range(1, 11)])

    def test_exact_hits(self):
        for term in ("借条", "银行流水", "保证", "夫妻", "微信", "利息"):
            expected = [(n, line) for n, line in enumerate(self.lines, 1) if term in line]
            self.assertTrue(expected, term)
            self.assertEqual([(n, line) for n, _, _, line in matches(self.lines, term)], expected)

    def test_page_resets(self):
        lines = ["词", "## 一", "### 页", "词", "## 二", "词"]
        self.assertEqual([p for _, _, p, _ in matches(lines, "词")], [None, "页", None])

    def test_literal_and_repeated(self):
        self.assertEqual([n for n, *_ in matches(["a", ".*", ".*"], ".*")], [2, 3])

    def test_heading_without_space(self):
        lines = ["## 第一批资料", "### 第1页", "##新批次", "借条"]
        self.assertEqual(list(matches(lines, "借条")), [(4, "新批次", None, "借条")])

    def test_empty(self):
        with self.assertRaises(ValueError):
            list(matches(self.lines, " "))

    def test_reference_links(self):
        root = SOURCE.parents[1]
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        links = re.findall(r"\((references/[^)]+)\)", skill)
        self.assertIn("references/source-material-ocr.md", links)
        self.assertIn("references/evidence-framework.md", links)
        for link in links:
            self.assertTrue((root / link).is_file(), link)
