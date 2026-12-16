# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 07
- **Họ tên:** Văn Phúc Sang
- **Lớp:** CNTT6
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Claude
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://claude.ai/share/da757acd-1b6f-4c8b-b18c-46b937c9dd14

## 4.6. Cặp đôi rời hàng chờ

> Chấm trực tiếp trên file snapstudio/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file snapstudio/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.01s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text


```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng |vòng while không chạy vì head là None, hàm chạy thẳng tới return False |
| TH2. Hàng chỉ có 1 cặp đôi, cặp đôi đó rời hàng |Đúng |node bị bỏ vừa là head vừa là tail. prev là None nên head = current.next (là None), và tail = prev cũng là None. |
| TH3. Cặp đôi cuối rời hàng, sau đó thêm 1 cặp đôi mới |Đúng |tail được lùi về DC-222, nên DC-444 nối đúng sau DC-222. Đây là chỗ dễ sai nhất nếu quên cập nhật tail, và code của bạn đã xử lý đúng |
| TH4. Mã đơn chụp không có trong hàng |Đúng | duyệt hết không thấy nên return False, không đổi gì trong hàng.|

### b) Độ phức tạp của roi_hang

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Phải duyệt từ đầu hàng, xấu nhất đi qua cả n cặp đôi. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ đổi vài con trỏ (`prev.next`, `head` hoặc `tail`) và giảm `_size`, không phụ thuộc n. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, vẫn là O(n). Danh sách liên kết đôi chỉ giúp gỡ node không cần biến `prev`, nhưng bước tìm node theo value vẫn phải duyệt từ đầu hàng nên vẫn O(n), và bước này quyết định độ phức tạp chung.
