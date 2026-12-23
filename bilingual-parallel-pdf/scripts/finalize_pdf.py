#!/usr/bin/env python3
"""补白并核验双语文档 PDF（A4 纵向正常单页排版，供用户自行在打印机驱动里打小册子）。

做两件事：
1. 把总页数用纯空白页补到 --multiple 的倍数（默认 4），空白页无页眉页脚、无页码；
2. 输出核验 JSON：页数、页面尺寸、补白页数、字体清单与嵌入状况、书签数、末段空白页文字量、文件大小。

用法：
  python3 finalize_pdf.py book.pdf                 # 原地补白 + 核验
  python3 finalize_pdf.py book.pdf -o out.pdf      # 另存
  python3 finalize_pdf.py book.pdf --multiple 4 --report report.json
"""

from __future__ import annotations

import argparse
import html as html_mod
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def die(msg: str) -> None:
    print(json.dumps({"ok": False, "error": msg}, ensure_ascii=False, indent=2))
    sys.exit(1)


def load_pypdf():
    try:
        import pypdf  # noqa: F401
        from pypdf import PdfReader, PdfWriter
        return PdfReader, PdfWriter
    except ImportError:
        die("缺少 pypdf：先运行 pip install pypdf")


def page_text(page) -> str:
    try:
        return (page.extract_text() or "").strip()
    except Exception:
        return ""


def font_report(pdf_path: Path, page_count: int) -> list[dict]:
    """用 pdffonts 读字体表；没有 poppler 时退回 pypdf 资源检查。"""
    pdffonts = shutil_which("pdffonts")
    if pdffonts:
        try:
            out = subprocess.run([pdffonts, str(pdf_path)], capture_output=True, text=True, timeout=60).stdout
            flags = re.compile(r"\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$")
            rows = []
            for line in out.splitlines()[2:]:
                m = flags.search(line)
                if not m:
                    continue
                head = line[: m.start()].rstrip()
                name = head.split("  ")[0].strip()
                tail = head[len(name):].strip()
                ftype = tail.split("Identity-")[0].strip()
                rows.append({"name": name, "type": ftype, "embedded": m.group(1) == "yes"})
            return rows
        except Exception:
            pass
    from pypdf import PdfReader
    reader = PdfReader(str(pdf_path))
    seen: dict[str, dict] = {}
    for page in reader.pages:
        try:
            fonts = page["/Resources"]["/Font"]
        except Exception:
            continue
        for key in list(fonts.keys()):
            f = fonts[key].get_object()
            base = str(f.get("/BaseFont", "?"))
            subtype = str(f.get("/Subtype", "?"))
            embedded = False
            desc = f.get("/FontDescriptor")
            if desc is not None:
                d = desc.get_object()
                embedded = any(k in d for k in ("/FontFile", "/FontFile2", "/FontFile3"))
            elif subtype == "/Type3":
                embedded = True
            entry = seen.setdefault(base, {"name": base, "type": subtype.lstrip("/"), "embedded": embedded})
            entry["embedded"] = entry["embedded"] or embedded
    return list(seen.values())


def shutil_which(name: str) -> str | None:
    for d in os.environ.get("PATH", "").split(os.pathsep):
        p = Path(d) / name
        if p.is_file() and os.access(p, os.X_OK):
            return str(p)
    return None



def parse_headings(path: Path) -> list[tuple[int, str]]:
    """从双语 HTML 里按顺序取出 h1/h2/h3 的纯文本（英文标题），用于生成书签。"""
    text = path.read_text(encoding="utf-8", errors="ignore")
    text = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", text, flags=re.S | re.I)
    rows = []
    for m in re.finditer(r"<h([1-3])\b[^>]*>(.*?)</h\1>", text, flags=re.S | re.I):
        inner = re.sub(r"<[^>]+>", " ", m.group(2))
        title = re.sub(r"\s+", " ", html_mod.unescape(inner)).strip()
        if title:
            rows.append((int(m.group(1)), title))
    return rows


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s).lower()


def add_bookmarks(writer, page_texts: list[str], headings: list[tuple[int, str]]) -> list[list]:
    """把标题按层级挂到包含该标题文字的页上（往后找，避免同名标题挂错页）。"""
    added, parents, cursor = [], {}, 0
    normed = [norm(t) for t in page_texts]
    for level, title in headings:
        key = norm(title)[:48]
        page = None
        if key:
            for i in range(cursor, len(normed)):
                if key in normed[i]:
                    page = i
                    break
            if page is None:
                for i in range(0, cursor):
                    if key in normed[i]:
                        page = i
                        break
        if page is None:
            continue
        cursor = page
        parent = None
        for l in range(level - 1, 0, -1):
            if l in parents:
                parent = parents[l]
                break
        item = writer.add_outline_item(title=title, page_number=page, parent=parent)
        parents[level] = item
        for l in range(level + 1, 4):
            parents.pop(l, None)
        added.append([level, title, page + 1])
    return added


def main() -> None:
    ap = argparse.ArgumentParser(description="补白到 N 的倍数并核验 PDF")
    ap.add_argument("pdf", type=Path)
    ap.add_argument("-o", "--out", type=Path, default=None)
    ap.add_argument("--multiple", type=int, default=4)
    ap.add_argument("--headings", type=Path, default=None, help="双语 HTML：把 h1/h2/h3 写成 PDF 书签")
    ap.add_argument("--report", type=Path, default=None)
    args = ap.parse_args()

    if not args.pdf.is_file():
        die(f"文件不存在：{args.pdf}")
    if args.multiple < 2:
        die("--multiple 至少为 2")

    PdfReader, PdfWriter = load_pypdf()
    reader = PdfReader(str(args.pdf))
    src_pages = len(reader.pages)
    if src_pages == 0:
        die("PDF 没有页面")
    target = ((src_pages + args.multiple - 1) // args.multiple) * args.multiple
    pad = target - src_pages

    headings = parse_headings(args.headings) if args.headings else []
    bookmarks_added: list[list] = []
    if pad or headings or (args.out and args.out != args.pdf):
        box = reader.pages[0].mediabox
        writer = PdfWriter()
        writer.append(reader)
        for _ in range(pad):
            writer.add_blank_page(width=float(box.width), height=float(box.height))
        if headings:
            page_texts = [page_text(p) for p in reader.pages] + [""] * pad
            bookmarks_added = add_bookmarks(writer, page_texts, headings)
        out = args.out or args.pdf.with_name(args.pdf.stem + ".pdf")
        if args.out is None:
            tmp = Path(tempfile.mkstemp(suffix=".pdf", dir=str(args.pdf.parent))[1])
            with tmp.open("wb") as fh:
                writer.write(fh)
            tmp.replace(args.pdf)
            out = args.pdf
        else:
            with out.open("wb") as fh:
                writer.write(fh)
    else:
        out = args.pdf
        if args.out and args.out != args.pdf:
            out.write_bytes(args.pdf.read_bytes())

    # 核验补白结果
    check = PdfReader(str(out))
    total = len(check.pages)
    last = check.pages[-1]
    pad_text = "".join(page_text(p) for p in check.pages[src_pages:]) if pad else ""
    sizes = sorted({f"{float(p.mediabox.width):.1f}x{float(p.mediabox.height):.1f}" for p in check.pages})
    fonts = font_report(out, total)
    not_embedded = [f["name"] for f in fonts if not f["embedded"]]
    type3 = [f["name"] for f in fonts if "Type 3" in f["type"] or "Type3" in f["type"]]
    try:
        bookmarks = len(check.outline)
    except Exception:
        bookmarks = 0

    result = {
        "ok": True,
        "pdf": str(out),
        "content_pages": src_pages,
        "pad_pages": pad,
        "total_pages": total,
        "multiple_ok": total % args.multiple == 0,
        "page_sizes_pt": sizes,
        "size_bytes": out.stat().st_size,
        "size_mb": round(out.stat().st_size / 1048576, 2),
        "fonts": fonts,
        "fonts_not_embedded": not_embedded,
        "type3_fonts": type3,
        "bookmarks": bookmarks,
        "bookmarks_added": bookmarks_added,
        "pad_pages_have_text": bool(pad_text),
        "pad_text_sample": pad_text[:80],
        "last_page_text_len": len(page_text(last)),
        "warnings": [],
    }
    if pad and pad_text:
        result["warnings"].append("补白页里检出文字，请确认空白页没有页眉页脚")
    if not_embedded:
        result["warnings"].append("存在未嵌入字体，交付前必须修复")
    if type3:
        result["warnings"].append("存在 Type 3 字体：某处未使用显式字体栈（常见于标题、::marker、@page 页脚）")
    if result["multiple_ok"] is False:
        result["warnings"].append("总页数不是倍数，补白失败")
    result["ok"] = not result["warnings"]

    if args.report:
        args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
