# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Nguyễn Tùng Dương
- **Lớp:** CNTT2
- **Link repository:** https://github.com/duonvipbn/HN-K25-CNTT2_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** Python 3.14.5

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_don_giat | O(n) | duyệt lần lượt tối đa n đơn giặt để tìm mã|
| loc_trung | O(n²) |mỗi đơn giặt kiểm tra duyệt hết ds |
| goi_het | O(n²) | Mỗi lần pop  dịch chuyển các phần tử còn lại trong ds |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text

def la_doi_xung(ma):

    if len(ma) == 1:
        return True

    if ma[0] != ma[-1]:
        return False

    return la_doi_xung(ma[1:-1])
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

 trường hợp chuỗi  dài 1 còn chuỗi độ dài chẵn cắt ngắn sẽ thành rỗn hàm không xử lý rỗng nên truy cập  ma[0] gây index error
