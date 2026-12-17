# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Nguyễn Tùng Dương
- **Lớp:** CNTT2
- **Link repository:** https://github.com/duonvipbn/HN-K25-CNTT2_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** (https://chatgpt.com/share/6b239675-f018-83ec-9219-4a6c0ede097a)

## 4.6. Đơn giặt rời hàng chờ

> Đã hoàn thiện phương thức `roi_hang` trong `cleanpro/hang_doi.py`.

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test bổ sung đúng tên theo yêu cầu: `test_roi_don_giat_cuoi_hang` và `test_roi_don_giat_dau_hang`. Test cuối hàng kiểm tra enqueue sau khi xóa để phát hiện lỗi không cập nhật `tail`; test đầu hàng kiểm tra `dequeue()` lấy đúng đơn kế tiếp.\n\n> Kết quả chạy `python -m pytest -q test_roi_hang.py` trong thư mục `cleanpro`:

```text
2 passed in 0.06s
```

## 4.8. Kiểm chứng và phân tích\n\n> Đã chạy `python kiem_chung.py` mà không sửa file `kiem_chung.py`.

### a) Kết quả chạy `python kiem_chung.py`

```text
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng | Đúng | |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Đúng | |
| TH4. Mã đơn giặt không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Có thể phải duyệt từ head qua toàn bộ n node mới tìm thấy node cần xóa hoặc kết luận không có. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật một vài liên kết next và head/tail, đồng thời giảm _size. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả `roi_hang` **không giảm, vẫn là O(n)**. Vì vẫn phải duyệt để tìm node có giá trị `value`; danh sách liên kết đôi chỉ giúp thao tác gỡ node đã tìm thấy thực hiện O(1) mà không cần giữ node đứng trước.\n\n## 4.9. Nộp bài\n\n- Repository: `HN-K25-CNTT2_CTDL-GT_H01` (sử dụng cùng repository cho Pha 1 và Pha 2).\n- Cần có ít nhất một commit cho Pha 1 trước mốc Pha 1 và một commit cho Pha 2 trước mốc Pha 2 theo lịch sử GitHub.\n- File ZIP bàn giao chỉ gồm mã nguồn và bài làm; không chứa thư mục `__pycache__` hoặc `.pytest_cache`.
