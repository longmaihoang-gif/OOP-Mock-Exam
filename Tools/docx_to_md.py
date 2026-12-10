#!/usr/bin/env python3
"""
Chuyển đổi file Word (.docx) sang Markdown (.md) kèm thư mục ảnh (images/).
Chỉ sử dụng thư viện chuẩn của Python (zipfile + xml.etree.ElementTree),
không cần cài đặt thư viện bên ngoài.

Cách dùng:
    python docx_to_md.py input.docx
    python docx_to_md.py input.docx -o output_folder
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET


NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "v": "urn:schemas-microsoft-com:vml",
}

W_NS = f"{{{NS['w']}}}"
R_NS = f"{{{NS['r']}}}"


def local_name(tag: str) -> str:
    """Trả về tên thẻ XML không kèm namespace."""
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def is_flag_enabled(rpr: ET.Element | None, tag_name: str) -> bool:
    """Kiểm tra cờ định dạng kiểu <w:b/> hoặc <w:b w:val='true'/>."""
    if rpr is None:
        return False
    el = rpr.find(f"w:{tag_name}", NS)
    if el is None:
        return False
    val = el.attrib.get(f"{W_NS}val", "").strip().lower()
    return val not in {"0", "false", "off", "none"}


def get_underline(rpr: ET.Element | None) -> bool:
    """Kiểm tra gạch chân <w:u w:val='single'/>."""
    if rpr is None:
        return False
    el = rpr.find("w:u", NS)
    if el is None:
        return False
    val = el.attrib.get(f"{W_NS}val", "single").strip().lower()
    return val not in {"", "none", "0", "false"}


def get_highlight_or_color(rpr: ET.Element | None) -> str | None:
    """Trả về mã màu/highlight nếu text được tô màu nổi bật (khác đen/auto)."""
    if rpr is None:
        return None

    hl = rpr.find("w:highlight", NS)
    if hl is not None:
        val = hl.attrib.get(f"{W_NS}val", "").strip().lower()
        if val and val != "none":
            return val

    color = rpr.find("w:color", NS)
    if color is not None:
        val = color.attrib.get(f"{W_NS}val", "").strip().upper()
        if val and val not in {"AUTO", "000000", "FFFFFF"}:
            return f"#{val}"

    return None


def load_relationships(zf: zipfile.ZipFile) -> dict[str, str]:
    """Đọc word/_rels/document.xml.rels để ánh xạ rId -> đường dẫn file media."""
    rels_path = "word/_rels/document.xml.rels"
    if rels_path not in zf.namelist():
        return {}

    root = ET.fromstring(zf.read(rels_path))
    rels: dict[str, str] = {}
    for rel in root:
        if local_name(rel.tag) != "Relationship":
            continue
        rid = rel.attrib.get("Id", "")
        target = rel.attrib.get("Target", "")
        if rid and target:
            # Chuẩn hóa đường dẫn tương đối bên trong thư mục word/
            normalized = target.lstrip("/")
            if not normalized.startswith("word/"):
                normalized = f"word/{normalized}"
            rels[rid] = normalized
    return rels


def extract_media_files(
    zf: zipfile.ZipFile, rels: dict[str, str], images_dir: Path, prefix: str
) -> dict[str, str]:
    """
    Giải nén toàn bộ ảnh từ word/media/ ra thư mục images_dir.
    Trả về dict ánh xạ rId -> đường dẫn tương đối dùng trong Markdown (vd: images/doc_image1.png).
    """
    images_dir.mkdir(parents=True, exist_ok=True)
    namelist = set(zf.namelist())
    rid_to_md_path: dict[str, str] = {}
    saved_targets: dict[str, str] = {}

    for rid, zip_target in rels.items():
        if not zip_target.startswith("word/media/") or zip_target not in namelist:
            continue

        if zip_target not in saved_targets:
            orig_name = Path(zip_target).name
            out_name = f"{prefix}_{orig_name}" if prefix else orig_name
            out_path = images_dir / out_name
            out_path.write_bytes(zf.read(zip_target))
            saved_targets[zip_target] = f"{images_dir.name}/{out_name}"

        rid_to_md_path[rid] = saved_targets[zip_target]

    return rid_to_md_path


def format_run_text(text: str, rpr: ET.Element | None, keep_styles: bool) -> str:
    """Áp dụng định dạng Markdown/HTML nhẹ cho đoạn text giữ nguyên khoảng trắng biên."""
    if not text or not keep_styles:
        return text

    leading = text[: len(text) - len(text.lstrip())]
    trailing = text[len(text.rstrip()) :]
    core = text.strip()
    if not core:
        return text

    bold = is_flag_enabled(rpr, "b")
    italic = is_flag_enabled(rpr, "i")
    underline = get_underline(rpr)
    color = get_highlight_or_color(rpr)

    if bold and italic:
        core = f"***{core}***"
    elif bold:
        core = f"**{core}**"
    elif italic:
        core = f"*{core}*"

    if underline:
        core = f"<u>{core}</u>"
    if color:
        core = f"<mark>{core}</mark>"

    return f"{leading}{core}{trailing}"


def extract_run_content(
    run: ET.Element, rid_to_md_path: dict[str, str], keep_styles: bool
) -> str:
    """Trích xuất văn bản và ảnh nhúng bên trong một thẻ <w:r>."""
    rpr = run.find("w:rPr", NS)
    parts: list[str] = []

    for child in run:
        tag = local_name(child.tag)
        if tag == "t":
            if child.text:
                parts.append(child.text)
        elif tag == "tab":
            parts.append("    ")
        elif tag in {"br", "cr"}:
            parts.append("\n")
        elif tag == "drawing":
            for blip in child.findall(".//a:blip", NS):
                rid = blip.attrib.get(f"{R_NS}embed") or blip.attrib.get(f"{R_NS}link")
                if rid and rid in rid_to_md_path:
                    parts.append(f"![image]({rid_to_md_path[rid]})")
        elif tag == "pict":
            for img_data in child.findall(".//v:imagedata", NS):
                rid = img_data.attrib.get(f"{R_NS}id")
                if rid and rid in rid_to_md_path:
                    parts.append(f"![image]({rid_to_md_path[rid]})")

    raw = "".join(parts)
    if not raw:
        return ""

    # Không bọc định dạng nếu run chỉ chứa ảnh
    if raw.startswith("![image](") and raw.endswith(")"):
        return raw

    return format_run_text(raw, rpr, keep_styles)


def extract_paragraph(
    p: ET.Element, rid_to_md_path: dict[str, str], keep_styles: bool
) -> str:
    """Chuyển một thẻ <w:p> thành một dòng/đoạn Markdown."""
    ppr = p.find("w:pPr", NS)
    heading_level = 0
    is_list_item = False

    if ppr is not None:
        pstyle = ppr.find("w:pStyle", NS)
        if pstyle is not None:
            style_val = pstyle.attrib.get(f"{W_NS}val", "")
            m = re.match(r"^(?:Heading|Title)(\d+)?$", style_val, re.IGNORECASE)
            if m:
                heading_level = int(m.group(1)) if m.group(1) else 1
                heading_level = max(1, min(heading_level, 6))
        if ppr.find("w:numPr", NS) is not None:
            is_list_item = True

    chunks: list[str] = []
    for child in p:
        tag = local_name(child.tag)
        if tag == "r":
            chunks.append(extract_run_content(child, rid_to_md_path, keep_styles))
        elif tag == "hyperlink":
            link_parts = [
                extract_run_content(r, rid_to_md_path, keep_styles)
                for r in child.findall("w:r", NS)
            ]
            chunks.append("".join(link_parts))

    text = "".join(chunks).strip()
    if not text:
        return ""

    if heading_level > 0:
        return f"{'#' * heading_level} {text}"
    if is_list_item:
        return f"- {text}"
    return text


def extract_table(
    tbl: ET.Element, rid_to_md_path: dict[str, str], keep_styles: bool
) -> str:
    """Chuyển thẻ <w:tbl> thành bảng Markdown."""
    rows: list[list[str]] = []

    for tr in tbl.findall("w:tr", NS):
        row_cells: list[str] = []
        for tc in tr.findall("w:tc", NS):
            cell_paras: list[str] = []
            for child in tc:
                if local_name(child.tag) == "p":
                    p_text = extract_paragraph(child, rid_to_md_path, keep_styles)
                    if p_text:
                        cell_paras.append(p_text)

            cell_text = "<br>".join(cell_paras).replace("\n", "<br>").replace("|", "\\|")
            row_cells.append(cell_text)

            # Hỗ trợ ô gộp ngang (gridSpan)
            tc_pr = tc.find("w:tcPr", NS)
            if tc_pr is not None:
                grid_span = tc_pr.find("w:gridSpan", NS)
                if grid_span is not None:
                    try:
                        span_count = int(grid_span.attrib.get(f"{W_NS}val", "1"))
                        for _ in range(max(0, span_count - 1)):
                            row_cells.append("")
                    except ValueError:
                        pass

        if row_cells:
            rows.append(row_cells)

    if not rows:
        return ""

    col_count = max(len(r) for r in rows)
    normalized_rows = [r + [""] * (col_count - len(r)) for r in rows]

    header = "| " + " | ".join(normalized_rows[0]) + " |"
    separator = "| " + " | ".join(["---"] * col_count) + " |"
    body = ["| " + " | ".join(r) + " |" for r in normalized_rows[1:]]

    return "\n".join([header, separator, *body])


def convert_docx_to_markdown(
    docx_path: Path,
    output_dir: Path | None = None,
    keep_styles: bool = True,
) -> tuple[Path, Path, int]:
    """
    Chuyển đổi file .docx sang file .md và thư mục images/.
    Trả về (đường_dẫn_md, thư_mục_images, số_lượng_ảnh).
    """
    if not docx_path.exists() or not docx_path.is_file():
        raise FileNotFoundError(f"Không tìm thấy file: {docx_path}")

    target_dir = output_dir if output_dir else docx_path.parent
    target_dir.mkdir(parents=True, exist_ok=True)
    images_dir = target_dir / "images"
    md_path = target_dir / f"{docx_path.stem}.md"

    with zipfile.ZipFile(docx_path, "r") as zf:
        if "word/document.xml" not in zf.namelist():
            raise ValueError("File không hợp lệ: thiếu word/document.xml")

        rels = load_relationships(zf)
        safe_prefix = re.sub(r"[^a-zA-Z0-9_-]+", "_", docx_path.stem).strip("_")
        rid_to_md_path = extract_media_files(zf, rels, images_dir, safe_prefix)

        doc_root = ET.fromstring(zf.read("word/document.xml"))
        body = doc_root.find("w:body", NS)
        if body is None:
            raise ValueError("Không tìm thấy thẻ w:body trong document.xml")

        blocks: list[str] = []
        for child in body:
            tag = local_name(child.tag)
            if tag == "p":
                p_text = extract_paragraph(child, rid_to_md_path, keep_styles)
                if p_text:
                    blocks.append(p_text)
            elif tag == "tbl":
                tbl_md = extract_table(child, rid_to_md_path, keep_styles)
                if tbl_md:
                    blocks.append(tbl_md)

    md_content = "\n\n".join(blocks) + "\n"
    md_path.write_text(md_content, encoding="utf-8")

    # Nếu không có ảnh nào được giải nén thì không cần giữ thư mục rỗng
    unique_images = set(rid_to_md_path.values())
    if not unique_images and images_dir.exists() and not any(images_dir.iterdir()):
        images_dir.rmdir()

    return md_path, images_dir, len(unique_images)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Chuyển file Word (.docx) sang Markdown (.md) + thư mục images/"
    )
    parser.add_argument("docx_file", nargs="?", help="Đường dẫn tới file .docx")
    parser.add_argument("-o", "--output", help="Thư mục lưu kết quả (mặc định: cùng thư mục file gốc)")
    parser.add_argument(
        "--plain",
        "--no-style",
        dest="plain",
        action="store_true",
        help="Chỉ giữ chữ, bảng và ảnh (bỏ định dạng đậm/nghiêng/gạch chân/tô màu)",
    )
    args = parser.parse_args()

    raw_path = args.docx_file
    plain_mode = args.plain
    if not raw_path:
        raw_path = input("Nhập (hoặc kéo thả) đường dẫn file .docx: ")
        raw_path = re.sub(r"^\s*&\s*", "", raw_path).strip().strip('"').strip("'")
        if raw_path and not plain_mode:
            ans = input("Chế độ --plain (chỉ giữ chữ + bảng + ảnh, bỏ định dạng)? [y/N]: ").strip().lower()
            plain_mode = ans in {"y", "yes", "1", "c", "co", "có"}

    if not raw_path:
        print("Chưa cung cấp đường dẫn file .docx.")
        return 1

    docx_path = Path(raw_path).expanduser().resolve()
    output_dir = Path(args.output).expanduser().resolve() if args.output else None

    try:
        md_path, images_dir, img_count = convert_docx_to_markdown(
            docx_path,
            output_dir=output_dir,
            keep_styles=not plain_mode,
        )
        print(f"Đã xuất Markdown: {md_path}")
        if img_count > 0:
            print(f"Đã giải nén {img_count} ảnh vào: {images_dir}")
        else:
            print("File .docx không có ảnh đính kèm.")
        return 0
    except Exception as exc:
        print(f"Lỗi chuyển đổi: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
