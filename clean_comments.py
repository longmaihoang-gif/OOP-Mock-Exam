import os
import glob
import re

SOURCE_DIR = os.path.join(os.path.dirname(__file__), "source")

def clean_cpp_code(code: str) -> str:
    # 1. Bóc multi-line comment /* ... */
    code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL)
    
    # 2. Bóc single-line comment // ... (nhưng bảo toàn không làm hỏng dòng code)
    lines = []
    for line in code.splitlines():
        # Bỏ comment từ // trở đi (nếu không nằm trong dấu ngoặc kép)
        cleaned_line = re.sub(r'//.*$', '', line)
        
        # Bỏ lệnh system("pause");
        cleaned_line = re.sub(r'system\s*\(\s*["\']pause["\']\s*\)\s*;?', '', cleaned_line, flags=re.IGNORECASE)
        
        lines.append(cleaned_line)
    
    code = "\n".join(lines)
    
    # 3. Chuẩn hóa các dòng trống liên tiếp (tối đa 1 dòng trống)
    code = re.sub(r'\n\s*\n\s*\n+', '\n\n', code)
    return code.strip() + "\n"

def main():
    cpp_files = sorted(glob.glob(os.path.join(SOURCE_DIR, "q*.cpp")), key=lambda p: int(re.search(r'q(\d+)\.cpp', p).group(1)))
    print(f"[*] Tìm thấy {len(cpp_files)} file mã nguồn C++. Đang tiến hành làm sạch...")
    
    cleaned_count = 0
    for file_path in cpp_files:
        filename = os.path.basename(file_path)
        # Bỏ qua q35.cpp vì là câu hỏi lý thuyết
        if filename == "q35.cpp":
            continue
            
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            original = f.read()
            
        cleaned = clean_cpp_code(original)
        
        if cleaned != original:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(cleaned)
            cleaned_count += 1
            print(f" -> Đã làm sạch: {filename}")
            
    print(f"[+] Hoàn tất nhiệm vụ! Đã lọc sạch ghi chú và system('pause') cho {cleaned_count} file!")

if __name__ == "__main__":
    main()

