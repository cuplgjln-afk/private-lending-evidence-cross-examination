"""Locate literal OCR matches by batch, page and original line number."""
import argparse
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "references/source-material-ocr.md"


def matches(lines, term):
    if not term.strip():
        raise ValueError("请输入非空关键词")
    batch, page = "总目录或前言", None
    for number, line in enumerate(lines, 1):
        if line.startswith("##") and not line.startswith("###"):
            batch, page = line[2:].strip(), None
        elif line.startswith("###"):
            page = line[3:].strip()
        if term in line:
            yield number, batch, page, line


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("term", help="按原文连续字符匹配")
    args = parser.parse_args()
    if not args.term.strip():
        parser.error("请输入非空关键词")
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    print("OCR 可能有错漏，须回查原件并另行核验法律依据。")
    count = 0
    for number, batch, page, line in matches(lines, args.term):
        count += 1
        print(f"{batch} / {page or '未分页'} / L{number}  {line}")
    print(f"命中 {count} 行。零命中不能排除 OCR 断行或识别错误。")
