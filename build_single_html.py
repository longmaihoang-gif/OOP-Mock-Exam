#!/usr/bin/env python3
"""
Đóng gói toàn bộ ExamSystem (HTML + CSS + JS + question.csv + code_file + theme + dữ liệu localStorage)
thành một file .html duy nhất (MockExam_Portable.html) chạy độc lập hoàn toàn qua file:// hoặc web tĩnh.
"""

import argparse
import csv
import io
import json
import re
from pathlib import Path


def read_text_optional(path: Path) -> str | None:
    if path.exists() and path.is_file():
        return path.read_text(encoding="utf-8-sig")
    return None


def read_json_optional(path: Path):
    text = read_text_optional(path)
    if text is None:
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None


def collect_code_files(base_dir: Path, csv_text: str) -> dict[str, str]:
    code_map: dict[str, str] = {}
    reader = csv.reader(io.StringIO(csv_text))
    rows = list(reader)
    if not rows:
        return code_map

    # Detect 12-col (code_file at idx 5) or 11-col (code_file at idx 4)
    header = [c.strip().lower() for c in rows[0]]
    code_idx = header.index("code_file") if "code_file" in header else None
    start_row = 1 if code_idx is not None else 0

    for row in rows[start_row:]:
        if not row:
            continue
        idx = code_idx if code_idx is not None else (5 if len(row) >= 12 else 4)
        if idx >= len(row):
            continue
        cf = row[idx].strip()
        if not cf:
            continue

        candidates = [
            base_dir / cf,
            base_dir / "source" / cf,
            base_dir / "extracted_cpp" / cf,
        ]
        for cand in candidates:
            if cand.exists() and cand.is_file():
                content = cand.read_text(encoding="utf-8-sig", errors="replace")
                clean_key = cf if cf.startswith("source/") else f"source/{cf}"
                code_map[cf] = content
                code_map[clean_key] = content
                break
    return code_map


def safe_json_for_script(obj) -> str:
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def build_portable_html(
    base_dir: Path,
    csv_path: Path,
    out_path: Path,
    seed_storage: bool = True,
    include_secret: bool = True,
) -> dict:
    html_text = (base_dir / "MockExam.html").read_text(encoding="utf-8")
    css_text = (base_dir / "MockExam.css").read_text(encoding="utf-8")
    js_text = (base_dir / "MockExam.js").read_text(encoding="utf-8")
    csv_text = csv_path.read_text(encoding="utf-8-sig")

    code_map = collect_code_files(base_dir, csv_text)

    secret_theme = None
    if include_secret:
        secret_theme = read_json_optional(base_dir / "gdd_secrets.json")
        if secret_theme is None:
            secret_theme = read_json_optional(base_dir / "gdd_secret.json")

    history_data = read_json_optional(base_dir / "exam_history.json") if seed_storage else None
    mistakes_data = read_json_optional(base_dir / "mistakes.json") if seed_storage else None
    mastery_data = read_json_optional(base_dir / "mastery.json") if seed_storage else None

    shim_script = f"""
/* === PORTABLE SINGLE-FILE BUNDLE SHIM === */
(function () {{
    const BUNDLED_CSV = {safe_json_for_script(csv_text)};
    const BUNDLED_CODE = {safe_json_for_script(code_map)};
    const BUNDLED_SECRET_THEME = {safe_json_for_script(secret_theme)};
    const SEED_HISTORY = {safe_json_for_script(history_data)};
    const SEED_MISTAKES = {safe_json_for_script(mistakes_data)};
    const SEED_MASTERY = {safe_json_for_script(mastery_data)};

    function seedIfMissing(key, val) {{
        if (val === null || val === undefined) return;
        try {{
            if (localStorage.getItem(key) === null) {{
                localStorage.setItem(key, JSON.stringify(val));
            }}
        }} catch (e) {{
            console.warn("Portable seed skipped for", key, e);
        }}
    }}

    seedIfMissing("GDD_MOCK_EXAM_HISTORY_v1", SEED_HISTORY);
    seedIfMissing("GDD_MISTAKE_IDS_v1", SEED_MISTAKES);
    seedIfMissing("GDD_QUESTION_MASTERY_v1", SEED_MASTERY);

    const origFetch = window.fetch ? window.fetch.bind(window) : null;
    window.fetch = async function (input, init) {{
        const rawUrl = typeof input === "string" ? input : (input && input.url ? input.url : "");
        const cleanUrl = rawUrl.split("?")[0].replace(/^\\.\\//, "");

        if (cleanUrl === "question.csv") {{
            return new Response(BUNDLED_CSV, {{
                status: 200,
                headers: {{ "Content-Type": "text/csv; charset=utf-8" }}
            }});
        }}
        if (cleanUrl === "gdd_secrets.json" || cleanUrl === "gdd_secret.json") {{
            if (BUNDLED_SECRET_THEME !== null) {{
                return new Response(JSON.stringify(BUNDLED_SECRET_THEME), {{
                    status: 200,
                    headers: {{ "Content-Type": "application/json; charset=utf-8" }}
                }});
            }}
            return new Response("Not found", {{ status: 404 }});
        }}
        if (Object.prototype.hasOwnProperty.call(BUNDLED_CODE, cleanUrl)) {{
            return new Response(BUNDLED_CODE[cleanUrl], {{
                status: 200,
                headers: {{ "Content-Type": "text/plain; charset=utf-8" }}
            }});
        }}
        if (cleanUrl.startsWith("/api/")) {{
            // Offline portable mode: localStorage is already the source of truth
            return new Response("Portable offline mode", {{ status: 404 }});
        }}
        if (origFetch) {{
            return origFetch(input, init);
        }}
        return new Response("Offline", {{ status: 404 }});
    }};
}})();
""".strip()

    safe_js = js_text.replace("</script", "<\\/script")
    safe_css = css_text.replace("</style", "<\\/style")

    # Inline CSS
    css_pattern = re.compile(r'<link\s+rel="stylesheet"\s+href="MockExam\.css[^"]*"\s*/?>', re.IGNORECASE)
    if not css_pattern.search(html_text):
        raise RuntimeError("Không tìm thấy thẻ <link rel=\"stylesheet\" href=\"MockExam.css...\"> trong MockExam.html")
    bundled_html = css_pattern.sub(lambda _: f"<style>\n{safe_css}\n    </style>", html_text, count=1)

    # Inline Shim + JS
    js_pattern = re.compile(r'<script\s+src="MockExam\.js[^"]*"\s*>\s*</script>', re.IGNORECASE)
    if not js_pattern.search(bundled_html):
        raise RuntimeError("Không tìm thấy thẻ <script src=\"MockExam.js...\"></script> trong MockExam.html")
    bundled_html = js_pattern.sub(
        lambda _: f"<script>\n{shim_script}\n    </script>\n    <script>\n{safe_js}\n    </script>",
        bundled_html,
        count=1,
    )

    out_path.write_text(bundled_html, encoding="utf-8")

    # Count questions in CSV for summary
    q_count = max(0, len(list(csv.reader(io.StringIO(csv_text)))) - 1)
    return {
        "out_path": str(out_path),
        "size_bytes": out_path.stat().st_size,
        "question_count": q_count,
        "code_files_bundled": len(code_map) // 2 if code_map else 0,
        "has_secret_theme": secret_theme is not None,
        "seeded_history": len(history_data) if isinstance(history_data, list) else 0,
        "seeded_mistakes": len(mistakes_data) if isinstance(mistakes_data, list) else 0,
        "seeded_mastery": len(mastery_data) if isinstance(mastery_data, dict) else 0,
    }


def main():
    base_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Đóng gói ExamSystem thành 1 file HTML duy nhất.")
    parser.add_argument("--csv", default="question.csv", help="Đường dẫn file CSV ngân hàng câu hỏi (mặc định: question.csv)")
    parser.add_argument("--out", default="MockExam_Portable.html", help="File HTML xuất ra (mặc định: MockExam_Portable.html)")
    parser.add_argument("--no-seed", action="store_true", help="Không nhúng dữ liệu exam_history/mistakes/mastery vào localStorage")
    parser.add_argument("--no-secret", action="store_true", help="Không nhúng gdd_secret.json (dùng giao diện học thuật mặc định)")
    args = parser.parse_args()

    csv_path = Path(args.csv)
    if not csv_path.is_absolute():
        csv_path = base_dir / csv_path

    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = base_dir / out_path

    stats = build_portable_html(
        base_dir=base_dir,
        csv_path=csv_path,
        out_path=out_path,
        seed_storage=not args.no_seed,
        include_secret=not args.no_secret,
    )
    print("Build portable HTML thành công!")
    for k, v in stats.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
