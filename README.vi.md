# BA Translator

[English](README.md) | [Tiếng Việt](README.vi.md)

Công cụ nhỏ giúp "phiên dịch" các câu yêu cầu mơ hồ từ khách hàng thành ý nghĩa kỹ thuật, chấm điểm cảnh báo **Scope Creep** và gợi ý cách trả lời — được xây dựng theo kiến trúc **4 tầng đa ngôn ngữ**.

## Kiến trúc & Cơ chế hoạt động

```text
HTML/CSS/JS (Giao diện)
   ↓  fetch("/dich?cau=...")
Python / Flask (API Gateway + glob tự dò file thực thi)
   ↓  subprocess.run([exe_path, yeu_cau])
Rust (CLI Core: phân tích từ khóa & xuất JSON)
   ↓  FFI (unsafe extern "C" + build.rs / cc crate)
C (Tầng lõi: do_dai_cau tính điểm theo độ dài chuỗi)
```

- **Frontend (`index.html`, `style.css`, `app.js`):** Nhận câu người dùng nhập, mã hóa query string bằng `encodeURIComponent`, gọi API Flask và hiển thị 3 thẻ kết quả (`y_nghia`, `muc_do`, `tra_loi`).
- **Backend (`server.py`):** Chạy Flask API có bật `flask-cors`, dùng `glob` tự tìm file `translator.exe` mới nhất (hỗ trợ cả `translator/target/` mặc định và thư mục build của Ruststudio), gọi chương trình Rust và trả JSON về web.
- **Logic Core (`translator/src/main.rs`):** Nhận tham số dòng lệnh, kiểm tra từ khóa (ví dụ: `"xịn hơn nữa"`), chuyển chuỗi sang `CString` để gọi hàm C, sau đó in kết quả dạng JSON.
- **Native Module (`translator/src/loi.c`, `translator/build.rs`):** Được Cargo tự động biên dịch qua crate `cc`, hàm `do_dai_cau(const char *str)` dùng `strlen` để trả về các mốc điểm cảnh báo (`10`, `30`, `50`, `100`).

## Cấu trúc thư mục

```text
BA_Translator/
├── index.html
├── style.css
├── app.js
├── server.py
└── translator/
    ├── Cargo.toml
    ├── build.rs
    └── src/
        ├── main.rs
        └── loi.c
```

## Cài đặt & Chạy thử

**Yêu cầu:** Python 3, Rust/Cargo và trình biên dịch C (MSVC trên Windows hoặc GCC trên Linux/macOS).

1. **Clone repo**
   ```bash
   git clone https://github.com/PhoenixReal/BA_translator.git
   cd BA_Translator
   ```

2. **Build lõi Rust + C**
   ```bash
   cd translator
   cargo build
   cd ..
   ```

3. **Cài đặt môi trường Python & chạy Flask server**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   # source .venv/bin/activate

   pip install -r requirements.txt
   flask --app server run
   ```

4. **Mở giao diện web**
   - Mở trực tiếp file `index.html` trên trình duyệt (hoặc dùng Live Server).
   - Nhập một câu yêu cầu bất kỳ (thử câu ngắn, câu dài hoặc có cụm `"xịn hơn nữa"`) rồi bấm **Phân tích & Dịch**.

> **Lưu ý:** Nếu `server.py` báo không tìm thấy `translator.exe`, hãy kiểm tra lại mẫu đường dẫn trong hàm `tim_file_rust()` sao cho khớp với thư mục build trên máy bạn.

## Hướng phát triển thêm

- **Mở rộng bộ từ khóa:** Thêm nhiều mẫu câu mơ hồ của khách hàng (hoặc tách từ khóa ra file JSON/TOML riêng để Rust đọc thay vì hardcode trong `main.rs`).
- **Nâng cấp hàm C:** Cải tiến `do_dai_cau` để đếm ký tự UTF-8 tiếng Việt chính xác hơn thay vì byte (`strlen`), hoặc kết hợp trọng số từ khóa từ Rust.
- **Đổi API sang `POST` JSON:** Gửi dữ liệu qua request body thay vì query string `?cau=...` để xử lý văn bản dài an toàn hơn.
- **Chuẩn hóa xuất JSON trong Rust:** Dùng crate `serde` / `serde_json` thay cho `println!` thủ công để tránh lỗi khi chuỗi chứa dấu ngoặc kép `"`.
- **Tăng trải nghiệm UI/UX:** Thêm các nút câu mẫu bấm nhanh, chế độ Dark Mode, hoặc đổi màu thẻ Scope Creep tự động theo mức điểm.
## Đóng góp

Mọi đóng góp đều được chào đón! Sau khi bạn đã chạy được dự án theo phần **Cài đặt & Chạy thử** ở trên:

1. **Fork** repo này và tạo nhánh mới: `git checkout -b feat/ten-tinh-nang`.
2. **Chỉnh sửa & kiểm thử** toàn luồng (`HTML/JS → Flask → Rust → C`).
   - Nhớ chạy lại `cargo build` nếu sửa code Rust/C, và cập nhật `requirements.txt` nếu thêm thư viện Python.
3. **Commit, push** nhánh của bạn rồi tạo **Pull Request** mô tả ngắn gọn thay đổi.