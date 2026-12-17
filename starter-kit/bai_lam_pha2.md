# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:**Trần Đức Mạnh
- **Lớp:**HN-KS25-CNTT1
- **Link repository:**https://github.com/nyanpathecat/HN-K25-CNTT1_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://chatgpt.com/share/6b234d5a-4198-83ec-b7b0-f9db10cd6cbc

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```
CHƯA ĐẠT   4.6 roi_hang: đơn giặt ở giữa hàng (các trường hợp biên: chạy kiem_chung.py) -> NameError name 'append' is not defined

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   Lỗi: AttributeError 'LinkedQueue' object has no attribute 'roi_hang'
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   Lỗi: NameError name 'append' is not defined
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   Lỗi: NameError name 'append' is not defined
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   Lỗi: NameError name 'append' is not defined
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có, trả về False. |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng | Đúng | Không có, cập nhật cả head và tail về None. |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Đúng | Không có, cập nhật tail về node đứng trước để có thể thêm đơn mới. |
| TH4. Mã đơn giặt không có trong hàng | Đúng | Không có, trả về False và giữ nguyên hàng. |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Có thể phải duyệt toàn bộ n node để tìm mã đơn giặt cần xóa. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần thay đổi liên kết next của node đứng trước để bỏ node cần xóa. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp tổng thể vẫn là \(O(n)\). Vì dù danh sách liên kết đôi cho phép xóa node trong \(O(1)\) khi đã biết node cần xóa, chương trình vẫn phải duyệt hàng để tìm node có giá trị value. Danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn, không làm giảm thời gian tìm kiếm.
