# PHÂN TÍCH VÀ THIẾT KẾ — BÀI 6: HỆ THỐNG HÀNG CHỜ PHA CHẾ CỦA THE COFFEE HOUSE

## 1. Phân tích Input / Output & Các bẫy dữ liệu (Edge Cases)

### Chức năng 1: Xem hàng chờ
- **Input:** Không cần nhập thêm; đọc danh sách `orders` hiện tại.
- **Output (thường):** In danh sách đã xếp theo `<stt>. <giờ đặt> | <mã đơn> | <tên món>`.
- **Output (bẫy hàng trống):** `Không có đơn chờ`.
- **Bẫy 5:** Không sửa danh sách gốc `orders`; không dùng `sort()`/`sorted()`. Giải pháp: sao chép `orders` trước khi chạy `insertion_sort_orders`.

### Chức năng 2: Nhận đơn
- **Input:** `mã đơn`, `giờ đặt (HH:MM)`, `tên món`.
- **Chuẩn hóa:** `ch106` → `CH106`.
- **Output (thường):** `Đã nhận <mã>`.
- **Output (bẫy lỗi — Bẫy 3):**
  - Sai mã đơn → `Lỗi: Mã đơn phải có dạng CH và 3 chữ số`
  - Trùng mã đơn → `Lỗi: Mã đơn đã có: <mã>`
  - Sai giờ đặt (`6:30`, `22:01`, ...) → `Lỗi: Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00`
  - Tên món trống → `Lỗi: Tên món không được để trống`

### Chức năng 3: Pha xong đơn sớm nhất
- **Input:** Không cần nhập thêm.
- **Output (thường):** Xóa đơn sớm nhất theo thứ tự `(giờ đặt, mã đơn)` khỏi hàng chờ và in `Mời nhận <mã>: <món> (đặt lúc <giờ>)`.
- **Output (bẫy hàng trống):** `Lỗi: Không có đơn chờ`.

### Chức năng 4: Đo hai cách xếp
- **Input:** 3 kích thước `n = 1000, 2000, 4000` đơn gần xếp xong (dùng chung cùng một đầu vào).
- **Output:** Bảng gồm cột `n | Insertion (ms) | Selection (ms) | bản chép (byte)`.

### Chức năng 5: Thoát
- Kết thúc vòng lặp menu.

---

## 2. Phân tích số phép so sánh (Insertion sort vs Selection sort)

Với `n` đơn **gần như đã xếp xong** (chỉ vài đơn lệch vị trí):
- **Insertion sort:** Với mỗi phần tử thứ `i`, vòng lặp `while` dừng ngay khi `order_key(copied[j]) <= current_key`. Do chỉ vài đơn lệch nên hầu hết phần tử chỉ so sánh **1 lần** → tổng số phép so sánh xấp xỉ **$O(n)$**.
- **Selection sort:** Luôn phải quét toàn bộ phần chưa sắp xếp từ `i + 1` đến `n - 1` để tìm phần tử nhỏ nhất, không phụ thuộc dữ liệu đã gần xếp hay chưa → tổng số phép so sánh luôn là $\frac{n(n-1)}{2} \approx O(n^2)$.

### Kết quả đo thực tế (Python 3.10.16)

```text
n | Insertion (ms) | Selection (ms) | bản chép (byte)
1000 | 1.0 | 157.7 | 8856
2000 | 1.9 | 620.9 | 16184
4000 | 3.8 | 2535.9 | 33048
```

Nhận xét:
- Trên dữ liệu gần xếp xong, **Insertion sort** nhanh hơn **Selection sort** rất nhiều lần.
- Khi `n` tăng gấp đôi (1000 → 2000 → 4000), thời gian của **Selection sort** tăng gần **4 lần** (đặc trưng $O(n^2)$), trong khi **Insertion sort** tăng gần tuyến tính ($O(n)$).

---

## 3. Bộ nhớ phụ của bản chép (`sys.getsizeof`)

- Cột `bản chép (byte)` đo kích thước đối tượng `list` chứa `n` tham chiếu (`[o[:] for o in sample]`).
- Khi `n` tăng gấp đôi (1000 → 2000 → 4000), số byte tăng tuyến tính $O(n)$ (mỗi phần tử trong mảng con trỏ của `list` chiếm 8 byte trên Python 64-bit, cộng thêm một ít bộ nhớ overhead của `list`).
- **Khi nào nên xếp tại chỗ (in-place) thay vì chép?**
  - Khi danh sách rất lớn và bộ nhớ RAM bị giới hạn.
  - Khi ta không cần giữ nguyên thứ tự gốc ban đầu (ví dụ hàng chờ nội bộ chỉ cần luôn ở trạng thái đã sắp xếp).
  - Ngược lại, chức năng **Xem hàng chờ** cần giữ nguyên thứ tự gốc nên ta phải xếp trên bản chép.
