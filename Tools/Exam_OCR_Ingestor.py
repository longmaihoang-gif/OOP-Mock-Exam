# -*- coding: utf-8 -*-
"""
=============================================================================
  EXAM OCR & INGESTION ENGINE (VISION MULTIMODAL PIPELINE) - V4 (DYNAMIC STITCH)
  Hệ thống trích xuất và giải đề tự động từ ảnh chụp đề thi LMS C++ OOP (DUT)
  - TỐI ƯU HÓA: Gom mẻ N ảnh / 1 lượt request (Tiết kiệm 80% Request & Quota API)
  - ĐỒNG BỘ ĐỘNG VỚI PROMPT.JSON: Tự động nạp Model, Thinking Budget, Topics C++
  - BẢO TOÀN CÂU GHÉP XUYÊN ẢNH (Cross-Image Question Reconstruction):
    + Ghép ngay tại chỗ nếu 2 mảnh nằm cùng 1 mẻ (Intra-batch Stitching)
    + Tự động phát hiện ảnh cụt ở cuối mẻ và gối đầu sang mẻ sau (Inter-batch Carry-Over)
    + Tự loại bỏ câu cụt hỏng không thể cứu vãn (Orphaned Truncation Guard)
  - Giải đề độc lập (Bỏ qua lựa chọn của sinh viên trong ảnh)
  - TỰ XÁC THỰC & PHẢN BIỆN LẠI ĐÁP ÁN (Double-Check Verification trong Thinking)
  - Phân loại chuẩn xác: Đơn đáp án & Chọn nhiều (Multi_Select:K)
  - CHỐNG TRÙNG LẶP THÔNG MINH (Deduplication Guard: tự đối chiếu ngân hàng)
  - Ghi chuẩn xác vào question.csv và dời ảnh hoàn tất sang processed_images
=============================================================================
"""

import os
import sys
import json
import csv
import time
import base64
import glob
import shutil
import re
import urllib.request
import urllib.error
from difflib import SequenceMatcher

if sys.platform.startswith('win'):
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CURRENT_DIR)
PROMPT_CONFIG_FILE = os.path.join(ROOT_DIR, "prompt.json")
QUESTION_CSV_FILE = os.path.join(ROOT_DIR, "question.csv")
INPUT_IMAGES_DIR = os.path.join(CURRENT_DIR, "input_images")
PROCESSED_IMAGES_DIR = os.path.join(CURRENT_DIR, "processed_images")

def get_api_key():
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if api_key:
        return api_key

    candidate_env_paths = [
        os.path.join(CURRENT_DIR, ".env"),
        os.path.join(os.path.dirname(CURRENT_DIR), ".env"),
    ]
    for env_path in candidate_env_paths:
        if os.path.exists(env_path):
            with open(env_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("GEMINI_API_KEY="):
                        val = line.split("=", 1)[1].strip().strip('"').strip("'")
                        if val:
                            return val

    print("\n🔑 Chưa phát hiện GEMINI_API_KEY trong hệ thống!")
    api_key = input("👉 Vui lòng nhập Gemini API Key vào đây: ").strip()
    if not api_key:
        print("❌ Chưa cung cấp API Key. Tiến trình bị hủy bỏ!")
        sys.exit(1)
    return api_key

def load_prompt_config():
    """Nạp toàn bộ cấu hình từ prompt.json (Model, Topics, Question Types, Difficulties)"""
    if os.path.exists(PROMPT_CONFIG_FILE):
        try:
            with open(PROMPT_CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"⚠️ [Cảnh báo]: Không thể đọc prompt.json ({e})")
    return {}

def build_system_prompt(config):
    """Xây dựng System Prompt động bằng cách liên kết trực tiếp với danh sách Topics và Dạng bài từ prompt.json"""
    topics = config.get("topics", [])
    topic_lines = []
    if topics:
        for t in topics:
            t_id = t.get("id", "")
            t_name = t.get("name", "")
            t_desc = t.get("description", "")
            topic_lines.append(f"- '{t_id}': {t_name}. Mô tả: {t_desc}")
        topics_str = "\n".join(topic_lines)
    else:
        topics_str = "- 'OOP_General': Các khái niệm lập trình hướng đối tượng và C++ tổng quát."

    q_types = config.get("question_types", {})
    q_types_lines = []
    if q_types:
        for k, v in q_types.items():
            if isinstance(v, dict):
                q_types_lines.append(f"- '{k}': {v.get('name', '')} - {v.get('instruction', '')}")
            else:
                q_types_lines.append(f"- '{k}'")
        q_types_str = "\n".join(q_types_lines)
    else:
        q_types_str = "- Output, Order_Trace, Calculation, Error_Check, Concept_Apply, Code_Completion, Multi_Select"

    prompt = f"""Bạn là Chuyên gia Khảo thí và Giảng viên Cao cấp môn NGUYÊN LÝ HỆ ĐIỀU HÀNH (Operating Systems) tại Đại học Bách Khoa (DUT LMS / MS Forms).
Nhiệm vụ của bạn là phân tích một mẻ ảnh chụp màn hình bài thi trắc nghiệm, bóc tách toàn bộ câu hỏi (bao gồm cả BẢNG BIỂU trong ảnh) và giải đề độc lập với độ chính xác học thuật 100%.

QUY TẮC BẤT BIẾN:
1. ĐỘC LẬP GIẢI ĐỀ (CRUCIAL): Bức ảnh có thể chứa vết tích tick chọn hoặc đáp án của sinh viên. MẶC KỆ VÀ BỎ QUA HOÀN TOÀN các lựa chọn này (vì có thể sinh viên làm SAI)! Bạn phải tự mình đọc kỹ đề bài, dữ liệu trong bảng, tính toán và suy luận theo lý thuyết Hệ điều hành để tìm ra đáp án đúng 100%.

2. BẢO VỆ TÍNH TOÀN VẸN & TRÍCH XUẤT BẢNG BIỂU CHÍNH XÁC:
   - Một bức ảnh có thể chứa 1, 2, 3 hoặc nhiều câu hỏi. Hãy bóc tách TẤT CẢ các câu hỏi trọn vẹn (bỏ qua các chữ rác của giao diện như "Clear my choice", "Đặt cờ", "Câu hỏi 10", "Đạt điểm 1,00", "(1 Point)").
   - Tuyệt đối KHÔNG tự ý đổi số liệu, sửa tên tiến trình/trang hay bịa thêm dữ kiện không có trong ảnh.

3. QUY TẮC GHÉP NỐI XUYÊN ẢNH VÀ XỬ LÝ ẢNH CỤT (CROSS-IMAGE STITCHING & TRUNCATION - CRUCIAL):
   Các bức ảnh trong mẻ được cung cấp theo đúng thứ tự thời gian/trình tự chụp liên tiếp. Một số câu hỏi dài do không vừa màn hình nên bị chụp thành 2 bức ảnh liên tiếp (ảnh trước chứa đề/bảng dở dang ở mép dưới, ảnh sau chứa phần tiếp theo hoặc các phương án A, B, C, D). Hãy áp dụng bộ quy tắc 3 cấp độ:
   - CẤP ĐỘ 1 (GHÉP NGAY TẠI CHỖ TRONG MẺ - ƯU TIÊN SỐ 1):
     Nếu phát hiện 2 bức ảnh LIÊN TIẾP TRONG CÙNG MẺ NÀY (ví dụ Ảnh N và Ảnh N+1) là 2 mảnh ghép của cùng 1 câu hỏi:
     -> BẮT BUỘC HỢP NHẤT (MERGE) hai mảnh này lại thành MỘT CÂU HỎI HOÀN CHỈNH DUY NHẤT để giải và trích xuất.
     -> Tự động loại bỏ các dòng chữ bị lặp lại (overlap) tại vết nối cuộn màn hình.
     -> Khi câu hỏi đã được ghép và trích xuất thành công, cả 2 ảnh N và N+1 đều được tính là ĐÃ XỬ LÝ XONG. TUYỆT ĐỐI KHÔNG đưa tên ảnh N hay N+1 vào danh sách 'incomplete_images'!
   - CẤP ĐỘ 2 (BÁO CỤT CHỜ MẺ SAU - CHỈ DÀNH CHO ẢNH CUỐI CÙNG CỦA MẺ):
     CHỈ VÀ CHỈ KHI bức ảnh CUỐI CÙNG của mẻ hiện tại có một câu hỏi bị cắt dở dang ở mép dưới, VÀ trong mẻ này CHƯA CÓ bức ảnh tiếp theo để ghép nối:
     -> KHÔNG đoán mò câu hỏi bị cắt đó.
     -> Ghi tên file của bức ảnh cuối mẻ này vào mảng 'incomplete_images': ["tên_file_cuối_mẻ"]. Hệ thống Python sẽ tự động giữ lại bức ảnh này để đưa vào đầu mẻ tiếp theo nhằm ghép với bức ảnh kế tiếp.
   - CẤP ĐỘ 3 (CỤT HOÀN TOÀN / KHÔNG KHỚP / ẢNH LỖI):
     Nếu một câu hỏi bị cắt dở nhưng bức ảnh tiếp theo là một câu hỏi hoàn toàn khác (không phải phần tiếp theo, không khớp logic), hoặc ảnh bị mất mát dữ liệu vĩnh viễn:
     -> BỎ QUA câu hỏi bị cắt đó (Truncation Guard).
     -> TUYỆT ĐỐI KHÔNG đưa tên ảnh vào 'incomplete_images' (để tránh lặp vô tận).

4. QUY TRÌNH TỰ XÁC THỰC & PHẢN BIỆN LẠI ĐÁP ÁN (DOUBLE-CHECK VERIFICATION - CRUCIAL):
   Trong không gian suy nghĩ (thinking process), trước khi chốt phương án cuối cùng, bạn BẮT BUỘC thực hiện quy trình 3 bước:
   - BƯỚC 1 (Phân tích & Mô phỏng từng bước - Dry-Run):
     + Nếu là bài lập lịch CPU (FCFS, SJF, SRTF, Priority, Round Robin): vẽ mốc thời gian Gantt từ t=0 (chú ý thời điểm vào arrival time, độc quyền vs không độc quyền, quy ước độ ưu tiên).
     + Nếu là bài bộ nhớ ảo / TLB / phân trang: kiểm tra từng bit Valid, Protection (R/W/X), Modified, Referenced, tính số bit offset/PT1/PT2 chính xác theo lũy thừa 2.
     + Nếu là bài lập lịch đĩa / cấp phát file: truy vết từng bước một cách cẩn thận.
   - BƯỚC 2 (Tự phản biện & Kiểm tra lại số liệu): Đối chiếu lại từng ô trong bảng trên ảnh, tính nhẩm lại lần 2 để chắc chắn không đọc nhầm hàng/cột.
   - BƯỚC 3 (Kiểm tra chéo các phương án nhiễu): Xác định rõ lý do vì sao từng phương án nhiễu là SAI. Chỉ khi đáp án đúng đã vượt qua toàn bộ các bước kiểm tra này mới đưa vào 'opt1'.

5. PHÂN LOẠI DẠNG BÀI (QUESTION_TYPE):
   Các dạng bài hợp lệ:
{q_types_str}
   Quy tắc đóng gói đáp án:
   - Câu trắc nghiệm chọn 1 đáp án (Radio Button): 'question_type' là một trong các dạng đơn ('Output', 'Order_Trace', 'Calculation', 'Error_Check', 'Concept_Apply', 'Code_Completion'). Trường 'opt1' là ĐÁP ÁN ĐÚNG NHẤT, 'opt2'..'opt4' là các đáp án gây nhiễu, 'opt5' để rỗng "".
   - Câu trắc nghiệm chọn nhiều đáp án (Multi-Select, ô vuông checkbox, hoặc có chữ "chọn tất cả", "chọn các đáp án đúng"): 'question_type' BẮT BUỘC có dạng 'Multi_Select:K' (K là số lượng ý đúng từ 0 đến số phương án). K đáp án ĐÚNG phải nằm liên tiếp từ 'opt1' đến 'optK'. Các trường 'opt' còn lại là phương án gây nhiễu/bẫy.

6. ĐỘ KHÓ (DIFFICULTY): Gán một trong các mức: 'Easy' | 'Medium' | 'Trap' | 'Smokescreen' | 'Boss'.

7. GIẢI THÍCH CHUYÊN SÂU (EXPLANATION):
   - Trình bày rõ từng bước tính toán, bảng truy vết hoặc cơ chế Nguyên lý Hệ điều hành đứng sau đáp án đúng, và chỉ ra sai sót của các phương án khác.
   - TUYỆT ĐỐI KHÔNG dùng các từ biến kỹ thuật như 'opt1', 'opt2', 'opt3', 'opt4' hay 'Ý 1', 'Ý 2' trong lời giải thích (vì client sẽ xáo trộn các đáp án A, B, C, D). Hãy trích dẫn trực tiếp nội dung hoặc khái niệm.

8. PHÂN LOẠI CHỦ ĐỀ (TOPIC PHÙ HỢP):
   Trường 'topic' BẮT BUỘC phải là chính xác một trong các 'id' chủ đề sau đây:
{topics_str}
   - 'Unknown': CHỈ dùng khi câu hỏi chắc chắn KHÔNG thuộc bất kỳ chủ đề nào ở trên (ví dụ: câu thuộc chương khác ngoài phạm vi, hoặc thiếu dữ kiện để phân loại). Tuyệt đối KHÔNG gượng ép gán vào các chủ đề trên nếu không khớp.

9. QUY TẮC BẢNG MARKDOWN & XUỐNG DÒNG TRUNG GIAN ([\\n]):
   - NẾU trong ảnh có BẢNG DỮ LIỆU (ví dụ bảng tiến trình, bảng TLB, bảng trang NRU...), BẮT BUỘC chuyển thành **Markdown Table** ngay trong trường 'question', dùng `[\\n]` để ngăn cách các dòng của bảng. Ví dụ:
     `Một hệ thống có bảng sau:[\\n][\\n]| Tiến trình | Thời điểm vào | Thời gian thực thi |[\\n]| --- | :---: | :---: |[\\n]| P1 | 1 | 4 |`
   - Nếu trong nội dung câu hỏi ('question'), các phương án lựa chọn ('opt1'..'opt5') hoặc giải thích ('explanation') có cấu trúc nhiều dòng (danh sách ý (1)(2)(3), hoặc các bước tính toán), hãy dùng ký hiệu `[\\n]` đại diện cho dấu xuống dòng.
   - Giao diện MockExam sẽ tự động chuyển `[\\n]` thành dấu ngắt dòng và render Markdown Table trực quan trên màn hình.

ĐỊNH DẠNG ĐẦU RA (BẮT BUỘC LÀ JSON OBJECT VỚI 2 TRƯỜNG):
{{
  "questions": [
    {{
      "topic": "Một_ID_Topic_Chính_Xác_Từ_Danh_Sách_Trên",
      "difficulty": "Easy|Medium|Trap|Smokescreen|Boss",
      "question_type": "Output|Order_Trace|Calculation|Error_Check|Concept_Apply|Code_Completion|Multi_Select:K",
      "question": "Nội dung đầy đủ của câu hỏi (kèm Markdown Table nếu ảnh có bảng)",
      "opt1": "Nội dung đáp án đúng",
      "opt2": "Nội dung đáp án gây nhiễu",
      "opt3": "Nội dung đáp án gây nhiễu",
      "opt4": "Nội dung đáp án gây nhiễu",
      "opt5": "",
      "explanation": "Giải thích chi tiết từng bước tính toán hoặc cơ chế Hệ điều hành..."
    }}
  ],
  "incomplete_images": ["tên_file_ở_cuối_mẻ_bị_cụt_chờ_mẻ_sau_nếu_có"]
}}
Nếu không có câu hỏi nào trọn vẹn, 'questions' là []. Nếu không có ảnh nào bị cụt chờ ghép mẻ sau, 'incomplete_images' là [].
"""
    return prompt

def normalize_text(text):
    text = text.lower().strip()
    text = re.sub(r'[\s\n\r\t]+', ' ', text)
    text = re.sub(r'[\.,\?\!\:;\'"\(chọn tất cả đáp án đúng\)|\(chọn tất cả các đáp án đúng\)]', '', text)
    return text.strip()

def load_existing_questions():
    """Tải ngân hàng câu hỏi hiện có để đối chiếu trùng lặp"""
    if not os.path.exists(QUESTION_CSV_FILE):
        return [], 0
    questions = []
    max_id = 0
    try:
        with open(QUESTION_CSV_FILE, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader, None)
            for row in reader:
                if row and len(row) >= 12:
                    try:
                        qid = int(row[0].strip())
                        if qid > max_id:
                            max_id = qid
                    except ValueError:
                        pass
                    questions.append({
                        "id": row[0].strip(),
                        "norm_q": normalize_text(row[4]),
                        "norm_opt1": normalize_text(row[6]),
                        "opts_combined": normalize_text(" ".join(row[6:10]))
                    })
    except Exception as e:
        print(f"⚠️ [Cảnh báo]: Không thể đọc question.csv ({e})")
    return questions, max_id

def is_duplicate(new_q, existing_questions):
    """Kiểm tra xem câu hỏi mới có bị trùng lặp với câu nào đã có trong ngân hàng không"""
    new_norm_q = normalize_text(new_q.get("question", ""))
    new_norm_opt1 = normalize_text(new_q.get("opt1", ""))
    new_opts_combined = normalize_text(" ".join([new_q.get(f"opt{i}", "") for i in range(1, 5)]))

    is_generic = len(new_norm_q) < 40 and "phát biểu nào sau đây là đúng" in new_norm_q

    for old_q in existing_questions:
        if is_generic:
            opt1_sim = SequenceMatcher(None, new_norm_opt1, old_q["norm_opt1"]).ratio()
            opts_sim = SequenceMatcher(None, new_opts_combined, old_q["opts_combined"]).ratio()
            if opt1_sim > 0.85 or opts_sim > 0.8:
                return True, old_q["id"]
        else:
            q_sim = SequenceMatcher(None, new_norm_q[:120], old_q["norm_q"][:120]).ratio()
            opt1_sim = SequenceMatcher(None, new_norm_opt1[:60], old_q["norm_opt1"][:60]).ratio()
            if q_sim > 0.85 and opt1_sim > 0.7:
                return True, old_q["id"]

    return False, None

def call_gemini_vision_batch(api_key, image_batch, system_prompt, preferred_model="gemini-3.5-flash-lite", thinking_budget=3072):
    """Gửi một mẻ gồm N ảnh trong cùng 1 request để tối ưu quota API"""
    parts = [
        {"text": "Dưới đây là một mẻ ảnh chụp màn hình bài thi trắc nghiệm được xếp theo đúng thứ tự thời gian. Hãy phân tích toàn bộ các bức ảnh này, chuyển bảng dữ liệu thành Markdown Table (nếu có) và bóc tách tất cả các câu hỏi trọn vẹn theo đúng hướng dẫn hệ thống."}
    ]

    for img_path in image_batch:
        filename = os.path.basename(img_path)
        try:
            with open(img_path, 'rb') as f:
                img_bytes = f.read()
            b64_data = base64.b64encode(img_bytes).decode('utf-8')

            mime_type = "image/jpeg"
            ext = os.path.splitext(img_path)[1].lower()
            if ext == ".png":
                mime_type = "image/png"

            parts.append({"text": f"\n--- [ẢNH ĐẦU VÀO: {filename}] ---"})
            parts.append({
                "inlineData": {
                    "mimeType": mime_type,
                    "data": b64_data
                }
            })
        except Exception as e:
            print(f"   ⚠️ Lỗi đọc file {filename}: {e}")

    candidate_models = [preferred_model, "gemini-3.8-flash", "gemini-3.5-flash", "gemini-2.5-flash"]
    seen = set()
    models_to_try = []
    for m in candidate_models:
        if m and m not in seen:
            seen.add(m)
            models_to_try.append(m)

    payload = {
        "contents": [
            {
                "role": "user",
                "parts": parts
            }
        ],
        "systemInstruction": {
            "parts": [{"text": system_prompt}]
        },
        "generationConfig": {
            "temperature": 0.2,
            "responseMimeType": "application/json"
        }
    }

    if thinking_budget > 0:
        payload["generationConfig"]["thinkingConfig"] = {
            "thinkingBudget": thinking_budget
        }

    req_data = json.dumps(payload).encode('utf-8')
    headers = {"Content-Type": "application/json"}

    for model_name in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
        print(f"   📡 Đang gửi mẻ ({len(image_batch)} ảnh) tới model: {model_name}...")
        for attempt in range(1, 3):
            try:
                req = urllib.request.Request(url, data=req_data, headers=headers, method="POST")
                with urllib.request.urlopen(req, timeout=120) as response:
                    res_body = response.read().decode('utf-8')
                    res_json = json.loads(res_body)

                    candidates = res_json.get("candidates", [])
                    if not candidates:
                        raise ValueError("Không nhận được candidate nào từ Gemini!")

                    parts = candidates[0].get("content", {}).get("parts", [])
                    content_text = ""
                    for p in parts:
                        if not p.get("thought", False) and "text" in p:
                            content_text += p["text"]
                    if not content_text and parts:
                        content_text = parts[-1].get("text", "")

                    cleaned = content_text.strip()
                    if "```json" in cleaned:
                        cleaned = cleaned.split("```json", 1)[1]
                        if "```" in cleaned:
                            cleaned = cleaned.split("```", 1)[0]
                    elif "```" in cleaned:
                        cleaned = cleaned.split("```", 1)[1]
                        if "```" in cleaned:
                            cleaned = cleaned.split("```", 1)[0]
                    cleaned = cleaned.strip()

                    # Trích xuất JSON Object hoặc JSON Array
                    start_brace = cleaned.find('{')
                    start_bracket = cleaned.find('[')

                    if start_brace != -1 and (start_bracket == -1 or start_brace < start_bracket):
                        end_brace = cleaned.rfind('}')
                        if end_brace != -1 and end_brace > start_brace:
                            parsed = json.loads(cleaned[start_brace:end_brace+1])
                            if isinstance(parsed, dict):
                                questions = parsed.get("questions", [])
                                incomplete = parsed.get("incomplete_images", [])
                                return questions, incomplete, model_name
                    elif start_bracket != -1:
                        end_bracket = cleaned.rfind(']')
                        if end_bracket != -1 and end_bracket > start_bracket:
                            parsed = json.loads(cleaned[start_bracket:end_bracket+1])
                            if isinstance(parsed, list):
                                return parsed, [], model_name

                    # Thử parse toàn bộ nếu không tìm thấy cặp dấu
                    parsed = json.loads(cleaned)
                    if isinstance(parsed, dict):
                        return parsed.get("questions", []), parsed.get("incomplete_images", []), model_name
                    elif isinstance(parsed, list):
                        return parsed, [], model_name

            except urllib.error.HTTPError as e:
                err_text = e.read().decode('utf-8', errors='ignore')
                print(f"   ⚠️ [HTTP {e.code}] ({model_name} lần {attempt}): {err_text[:90]}...")
                if e.code == 503 or e.code == 429:
                    time.sleep(5)
                    break
                time.sleep(2)
            except Exception as e:
                print(f"   ⚠️ Lỗi ({model_name} lần {attempt}): {e}")
                time.sleep(2)

    return None, [], None

SOURCE_DIR = os.path.join(ROOT_DIR, "source")

CODE_START_PATTERNS = [
    r'(?m)^\s*#\s*include\b',
    r'(?m)^\s*using\s+namespace\b',
    r'(?m)^\s*template\s*<',
    r'(?m)^\s*(?:class|struct)\s+\w+[\w\s:]*\{',
    r'(?m)^\s*(?:void|int|double|float|bool|char)\s+(?:main|\w+)\s*\([^)]*\)\s*\{',
    r'(?m)^\s*try\s*\{',
]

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

def append_to_question_csv(question_item, next_id, default_topic="OOP_General"):
    os.makedirs(SOURCE_DIR, exist_ok=True)
    raw_question = question_item.get("question", "").strip()
    q_type = question_item.get("question_type", "Concept_Apply")

    code_content = question_item.get("code_content", "").strip()
    code_filename = ""
    clean_question = raw_question

    if code_content:
        code_filename = f"q{next_id}.cpp"
        with open(os.path.join(SOURCE_DIR, code_filename), "w", encoding="utf-8") as f_cpp:
            f_cpp.write(code_content + "\n")
    else:
        split_pos = find_code_split_point(raw_question)
        if split_pos is not None:
            clean_question = raw_question[:split_pos].strip()
            cpp_code = raw_question[split_pos:].strip()
            if not clean_question:
                clean_question = "Kết quả thực hiện đoạn chương trình sau là gì?" if q_type == "Output" else "Cho đoạn mã nguồn sau:"
            code_filename = f"q{next_id}.cpp"
            with open(os.path.join(SOURCE_DIR, code_filename), "w", encoding="utf-8") as f_cpp:
                f_cpp.write(cpp_code + "\n")

    def sanitize_field(val):
        if not val:
            return ""
        # Chuẩn hóa an toàn các dạng [[\n]], [\n], \r\n, \n thành ký tự trung gian chuẩn [\n]
        s = re.sub(r'\[+[\\]*n\]+', '\n', str(val)).replace("\r\n", "\n")
        return s.replace("\n", "[\\n]").strip()

    raw_topic = (question_item.get("topic") or "").strip()
    if raw_topic.lower() in {"unknown", "unknow"}:
        raw_topic = "Unknown"

    row = [
        str(next_id),
        raw_topic or default_topic,
        question_item.get("difficulty", "Medium"),
        q_type,
        sanitize_field(clean_question),
        code_filename,
        sanitize_field(question_item.get("opt1", "")),
        sanitize_field(question_item.get("opt2", "")),
        sanitize_field(question_item.get("opt3", "")),
        sanitize_field(question_item.get("opt4", "")),
        sanitize_field(question_item.get("opt5", "")),
        sanitize_field(question_item.get("explanation", ""))
    ]

    with open(QUESTION_CSV_FILE, 'a', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(row)

    return code_filename

def main():
    print("""
╔═════════════════════════════════════════════════════════════════════╗
║         DUT LMS EXAM OCR & QUESTION INGESTION ENGINE                ║
║    Trích xuất & Tự động ghép nối đề thi (kèm bảng) xuyên ảnh bằng AI  ║
║     (Hỗ trợ câu hỏi dài 2 ảnh & Thuật toán Carry-Over hàng đợi)     ║
╚═════════════════════════════════════════════════════════════════════╝
""")

    os.makedirs(INPUT_IMAGES_DIR, exist_ok=True)
    os.makedirs(PROCESSED_IMAGES_DIR, exist_ok=True)

    image_patterns = ["*.jpg", "*.jpeg", "*.png", "*.JPG", "*.PNG"]
    image_files = []
    for pat in image_patterns:
        image_files.extend(glob.glob(os.path.join(INPUT_IMAGES_DIR, pat)))
    image_files = sorted(list(set(image_files)))

    if not image_files:
        print(f"📦 Không còn bức ảnh nào trong {INPUT_IMAGES_DIR} để xử lý!")
        return

    config = load_prompt_config()
    settings = config.get("generation_settings", {})
    preferred_model = settings.get("default_model", "gemini-3.5-flash-lite")
    thinking_budget = settings.get("thinking_budget", 3072)
    batch_size = settings.get("batch_size", 5)
    cooldown_seconds = settings.get("cooldown_seconds", 3.5)

    topics = config.get("topics", [])
    default_topic = topics[0]["id"] if topics and "id" in topics[0] else "OOP_General"

    system_prompt = build_system_prompt(config)

    api_key = get_api_key()
    existing_questions, current_max_id = load_existing_questions()

    print(f"📂 Tìm thấy: {len(image_files)} bức ảnh trong hàng đợi xử lý.")
    print(f"⚡ Chế độ gom mẻ cơ sở: {batch_size} ảnh/request + Tự động gối đầu nếu phát hiện ảnh bị cắt nối giữa mẻ.")
    print(f"🎯 Ngân hàng hiện tại đang có: {len(existing_questions)} câu hỏi (Max ID: {current_max_id})")
    print(f"🤖 Mô hình nạp từ prompt.json: {preferred_model} (Thinking budget: {thinking_budget})")
    print(f"📚 Đã liên kết động {len(topics)} chủ đề từ prompt.json (Chủ đề mặc định: '{default_topic}')\n")

    next_id = current_max_id + 1
    total_ingested = 0

    queue = list(image_files)
    carried_over = []
    b_idx = 1

    while queue or carried_over:
        # Lấy ảnh bị cụt dở dang của mẻ trước làm ảnh mở đầu
        current_batch = list(carried_over)
        carried_over = []

        # Bổ sung thêm ảnh mới từ queue vào mẻ
        needed = max(1, batch_size - len(current_batch)) if queue else 0
        while queue and needed > 0:
            current_batch.append(queue.pop(0))
            needed -= 1

        batch_names = [os.path.basename(p) for p in current_batch]
        print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"📸 [MẺ {b_idx}] Đang phân tích {len(current_batch)} ảnh: {', '.join(batch_names)}... (Còn {len(queue)} ảnh trong hàng đợi)")

        extracted_questions, incomplete_names, model_used = call_gemini_vision_batch(
            api_key=api_key,
            image_batch=current_batch,
            system_prompt=system_prompt,
            preferred_model=preferred_model,
            thinking_budget=thinking_budget
        )

        if extracted_questions is None:
            print(f"❌ Thất bại khi phân tích mẻ {b_idx}. Giữ nguyên {len(current_batch)} ảnh trong thư mục để kiểm tra lại.")
            break

        if len(extracted_questions) == 0:
            print(f"⚠️ Không tìm thấy câu hỏi trọn vẹn nào trong mẻ này.")
        else:
            print(f"✨ Trích xuất được {len(extracted_questions)} câu hỏi (qua model: {model_used}):")
            for q_idx, q in enumerate(extracted_questions, start=1):
                # Kiểm tra trùng lặp
                dup, dup_id = is_duplicate(q, existing_questions)
                if dup:
                    print(f"   ⚠️ [BỎ QUA DO TRÙNG LẶP]: Trùng với câu ID {dup_id} trong ngân hàng!")
                    continue

                q_text = q.get("question", "")[:60].replace('\n', ' ')
                q_type = q.get("question_type", "")
                q_topic = (q.get("topic") or default_topic).strip()
                if q_topic.lower() in {"unknown", "unknow"}:
                    q_topic = "Unknown"
                q_opt1 = q.get("opt1", "")[:40].replace('\n', ' ')
                print(f"   [{q_idx}] ID {next_id} [{q_topic}] ({q_type}): {q_text}...")
                if q_topic == "Unknown":
                    print("       ⚠️ [CẦN RÀ LẠI]: Câu này được AI gắn nhãn 'Unknown' (có thể ngoài phạm vi 3 chương).")
                print(f"       ✅ Đáp án đúng: {q_opt1}...")

                saved_file = append_to_question_csv(q, next_id, default_topic=default_topic)
                if saved_file:
                    print(f"       💻 Đã tạo mã nguồn: source/{saved_file}")
                existing_questions.append({
                    "id": str(next_id),
                    "norm_q": normalize_text(q.get("question", "")),
                    "norm_opt1": normalize_text(q.get("opt1", "")),
                    "opts_combined": normalize_text(" ".join([q.get(f"opt{i}", "") for i in range(1, 5)]))
                })
                next_id += 1
                total_ingested += 1

        # Xử lý dời ảnh sang processed_images hoặc giữ lại cho mẻ sau
        to_move = []
        for img_path in current_batch:
            filename = os.path.basename(img_path)
            # Chỉ giữ lại gối đầu nếu ảnh nằm trong danh sách AI báo cụt VÀ vẫn còn ảnh trong hàng đợi để ghép
            if filename in incomplete_names and len(queue) > 0:
                print(f"   🔄 [CHỜ GHÉP ẢNH]: Phát hiện '{filename}' bị cụt ở đuôi. Tự động giữ lại gối đầu sang mẻ sau!")
                carried_over.append(img_path)
            else:
                to_move.append(img_path)

        for img_path in to_move:
            filename = os.path.basename(img_path)
            dest_path = os.path.join(PROCESSED_IMAGES_DIR, filename)
            try:
                shutil.move(img_path, dest_path)
            except Exception as e:
                print(f"⚠️ Không thể di chuyển ảnh {filename}: {e}")

        if to_move:
            print(f"📦 Đã hoàn tất và di chuyển {len(to_move)} ảnh sang: processed_images/")

        b_idx += 1
        time.sleep(cooldown_seconds)  # Cooldown an toàn giữa các mẻ để tránh rate limit RPM

    print("\n" + "═"*65)
    print(f"🎉 CHIẾN DỊCH KHAI QUẬT HOÀN TẤT!")
    print(f"✅ Đã bổ sung thành công: {total_ingested} câu hỏi mới độc bản vào question.csv")
    print(f"📊 Tổng số câu hỏi hiện tại trong ngân hàng: {len(existing_questions)}")
    print("═"*65)

if __name__ == "__main__":
    main()
