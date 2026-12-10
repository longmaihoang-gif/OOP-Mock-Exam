# -*- coding: utf-8 -*-
"""
=============================================================================
  LOCAL EXCEPTION QUESTION EXTRACTOR & IMPORTER
  Quét toàn bộ thư mục extracted_cpp để lọc câu hỏi về Ngoại lệ (Exception)
  - 100% Local, không cần API Key, không tốn token.
  - Phân loại tự động theo 12 Topics của prompt.json & Exception.pdf.
  - Tách mã nguồn sạch vào source/ và đồng bộ vào question.csv.
=============================================================================
"""

import os
import sys
import re
import csv
import json

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CURRENT_DIR)
QUESTION_CSV_FILE = os.path.join(ROOT_DIR, "question.csv")
SOURCE_DIR = os.path.join(ROOT_DIR, "source")
EXTRACTED_DIR = os.path.join(ROOT_DIR, "extracted_cpp")
PROMPT_FILE = os.path.join(ROOT_DIR, "prompt.json")

def ensure_dirs():
    os.makedirs(SOURCE_DIR, exist_ok=True)

def is_exception_file(content):
    keywords = [
        r'\btry\b', r'\bcatch\b', r'\bthrow\b',
        r'stdexcept', r'<exception>', r'unexpected',
        r'bad_exception', r'terminate', r'invalid_argument'
    ]
    for kw in keywords:
        if re.search(kw, content, re.IGNORECASE):
            return True
    return False

def determine_topic(code_and_comment):
    text = code_and_comment
    if "set_unexpected" in text or "unexpected" in text or "throw()" in text or "throw(" in text:
        return "Exception_Specification_Unexpected"
    if "terminate" in text or "Abort" in text:
        return "Termination_Mechanism"
    if "Derived" in text and "Base" in text:
        return "Inheritance_Catch_Order_Slicing"
    if "catch (...)" in text or "catch(...)" in text:
        return "Catch_All_Wildcard"
    if "invalid_argument" in text or "numeric_limits" in text or "bad_alloc" in text or "std::exception" in text or "<exception>" in text:
        if "return invalid_argument" in text:
            return "Traditional_Error_vs_Exception"
        return "Standard_Exceptions_Library"
    if "strcpy" in text and "ptr" in text:
        return "Traditional_Error_vs_Exception"
    if "sizeof(ptr)" in text or "new char" in text or "new double" in text:
        return "Stack_Unwinding_Memory_Management"
    if "char* e" in text or "char *e" in text:
        return "Exception_Matching_Rules"
    return "Exception_Basics_Syntax"

def scan_and_report():
    ensure_dirs()
    print("🔍 Đang quét các tệp C++ liên quan đến Ngoại lệ...")
    matched_files = []
    for root, _, files in os.walk(EXTRACTED_DIR):
        for f in sorted(files):
            if f.endswith('.cpp'):
                p = os.path.join(root, f)
                try:
                    with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                        content = fp.read()
                    if is_exception_file(content):
                        matched_files.append((p, content))
                except Exception as e:
                    pass
    print(f"✨ Tìm thấy {len(matched_files)} tệp chứa nội dung ngoại lệ!")
    return matched_files

if __name__ == "__main__":
    scan_and_report()
