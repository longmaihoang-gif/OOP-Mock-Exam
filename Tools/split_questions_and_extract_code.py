# -*- coding: utf-8 -*-
"""
=============================================================================
  C++ EXAM QUESTION & CODE EXTRACTOR (DATA REFINER & SOURCE GENERATOR)
  Tự động phân tách lời dẫn và mã nguồn C++ trong question.csv:
  - Nhận diện ranh giới giữa Lời dẫn câu hỏi và Đoạn mã C++
  - Tách mã C++ ra lưu vào source/q{ID}.cpp
  - Cập nhật lại question.csv (cột question chỉ còn lời dẫn, cột code_file trỏ đến q{ID}.cpp)
  - Tự động sao lưu question.csv.bak trước khi xử lý
=============================================================================
"""

import os
import sys
import csv
import re
import shutil

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CURRENT_DIR)
QUESTION_CSV = os.path.join(ROOT_DIR, "question.csv")
BACKUP_CSV = os.path.join(ROOT_DIR, "question.csv.bak")
SOURCE_DIR = os.path.join(ROOT_DIR, "source")

# Các mẫu regex nhận diện điểm bắt đầu của mã C++
CODE_START_PATTERNS = [
    r'(?m)^\s*#\s*include\b',                       # #include <...>
    r'(?m)^\s*using\s+namespace\b',                 # using namespace std;
    r'(?m)^\s*template\s*<',                        # template <class T>
    r'(?m)^\s*(?:class|struct)\s+\w+[\w\s:]*\{',    # class Base {
    r'(?m)^\s*(?:void|int|double|float|bool|char)\s+(?:main|\w+)\s*\([^)]*\)\s*\{', # int main() {
    r'(?m)^\s*try\s*\{',                            # try {
]

def unescape_intermediate(text: str) -> str:
    """Chuyển đổi [[\n]], [\n], [n], v.v. thành \n thực tế để phân tích."""
    if not text:
        return ""
    return re.sub(r'\[+[\\]*n\]+', '\n', text)

def find_code_split_point(text: str):
    """Tìm vị trí bắt đầu của mã C++ trong chuỗi văn bản."""
    earliest_pos = None
    for pattern in CODE_START_PATTERNS:
        match = re.search(pattern, text)
        if match:
            pos = match.start()
            if earliest_pos is None or pos < earliest_pos:
                earliest_pos = pos
    return earliest_pos

def process_question_bank():
    print("""
╔═════════════════════════════════════════════════════════════════════╗
║     C++ QUESTION & CODE SPLITTER / SOURCE GENERATOR                 ║
║   Tự động tách mã C++ vào thư mục source/ và chuẩn hóa CSV          ║
╚═════════════════════════════════════════════════════════════════════╝
""")

    if not os.path.exists(QUESTION_CSV):
        print(f"❌ Không tìm thấy file: {QUESTION_CSV}")
        return

    # 1. Sao lưu question.csv
    shutil.copy2(QUESTION_CSV, BACKUP_CSV)
    print(f"🛡️ Đã tạo bản sao lưu an toàn: {os.path.basename(BACKUP_CSV)}")

    os.makedirs(SOURCE_DIR, exist_ok=True)

    rows = []
    with open(QUESTION_CSV, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for r in reader:
            if r:
                rows.append(r)

    print(f"📂 Tìm thấy {len(rows)} câu hỏi cần kiểm tra và phân tách.\n")

    code_extracted_count = 0
    theory_count = 0
    updated_rows = []

    for row in rows:
        if len(row) < 12:
            # Bổ sung đủ 12 cột nếu thiếu
            row += [""] * (12 - len(row))

        qid_str = row[0].strip()
        try:
            qid = int(qid_str)
        except ValueError:
            qid = qid_str

        q_type = row[3].strip()
        raw_question = row[4].strip()
        existing_code_file = row[5].strip()

        # Nếu đã có code_file và file đã tồn tại trong source/ thì giữ nguyên
        if existing_code_file and os.path.exists(os.path.join(SOURCE_DIR, existing_code_file)):
            updated_rows.append(row)
            continue

        # Giải mã các ký tự xuống dòng trung gian để phân tích cấu trúc C++
        unescaped_q = unescape_intermediate(raw_question)
        split_pos = find_code_split_point(unescaped_q)

        if split_pos is not None:
            # Phát hiện có mã nguồn C++
            question_lead = unescaped_q[:split_pos].strip()
            cpp_code = unescaped_q[split_pos:].strip()

            # Nếu lời dẫn bị rỗng (ví dụ câu hỏi bắt đầu thẳng bằng #include)
            if not question_lead:
                if q_type == "Output":
                    question_lead = "Kết quả thực hiện đoạn chương trình sau là gì?"
                elif q_type == "Error_Check":
                    question_lead = "Đoạn chương trình sau có lỗi hay không?"
                else:
                    question_lead = "Cho đoạn mã nguồn sau:"

            code_filename = f"q{qid}.cpp"
            code_filepath = os.path.join(SOURCE_DIR, code_filename)

            # Lưu file mã nguồn C++ vào source/
            with open(code_filepath, "w", encoding="utf-8") as f_cpp:
                f_cpp.write(cpp_code + "\n")

            # Cập nhật hàng CSV: cột 4 là lời dẫn, cột 5 là tên file code
            row[4] = question_lead.replace('\n', '[\\n]')
            row[5] = code_filename
            code_extracted_count += 1
            print(f" -> [ID {qid:02d}] 💻 Đã tách code -> {code_filename} (Lời dẫn: {question_lead[:45]}...)")
        else:
            # Không phát hiện code -> Câu hỏi lý thuyết
            row[4] = unescaped_q.replace('\n', '[\\n]')
            row[5] = ""
            theory_count += 1
            print(f" -> [ID {qid:02d}] 📖 Câu lý thuyết thuần (Không có file code)")

        # Chuẩn hóa tất cả các cột văn bản về chuẩn [\n] duy nhất, dọn dẹp [[\n]]
        for col_idx in range(4, len(row)):
            if row[col_idx]:
                clean_col = unescape_intermediate(str(row[col_idx])).replace('\r\n', '\n')
                row[col_idx] = clean_col.replace('\n', '[\\n]').strip()

        updated_rows.append(row)

    # 2. Ghi lại file question.csv đã được làm sạch
    with open(QUESTION_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        if header:
            writer.writerow(header)
        for r in updated_rows:
            writer.writerow(r)

    print("\n" + "═" * 65)
    print("🎉 QUÁ TRÌNH TÁCH MÃ NGUỒN HOÀN TẤT XUẤT SẮC!")
    print(f"💻 Tổng số file C++ đã tạo trong source/: {code_extracted_count} file")
    print(f"📖 Tổng số câu lý thuyết giữ nguyên: {theory_count} câu")
    print(f"✅ File {os.path.basename(QUESTION_CSV)} đã được cập nhật chuẩn 12 cột!")
    print("═" * 65)

if __name__ == "__main__":
    process_question_bank()
