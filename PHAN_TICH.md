# Phân tích và thiết kế: báo cáo sản lượng Vinamilk

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản lượng từng ngày | Không có | `Ngày <i>: <v> nghìn hộp` và `Có <n> ngày` | Không có |
| 2. Chạy loạt yêu cầu | `text` (`str`, dạng `"T a b; K k"`) | Mỗi yêu cầu một dòng (`Ngày <a> đến <b>: <t> nghìn hộp` hoặc `Kỳ <k> ngày cao nhất: ngày <s> đến <e>, <t> nghìn hộp`) và `Đã chạy <m> yêu cầu` | Rỗng: `Lỗi: Chưa nhập yêu cầu nào`; yêu cầu thứ `m` sai: `Lỗi: Yêu cầu thứ <m> không hợp lệ: <chuỗi>` (không chạy yêu cầu nào) |
| 3. Đo bản cũ và bản mới | Không có | Bảng `n \| bản cũ (ms) \| bản mới (ms)` cho `n = 2000, 4000, 8000` | Không có |
| 4. Thoát | Không có | `Đã lưu báo cáo sản lượng. Tạm biệt!` và thoát | Nhập ngoài 1..4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `output = make_output()`.
2. Lặp vô hạn: in menu (`show_menu()`), đọc `choice`.
3. Rẽ nhánh theo `choice` (`"1"`..`"4"`), bọc trong `try ... except ValueError as err:` để in `Lỗi: {err}` mà không dừng chương trình.
4. Nếu `choice == "4"`, in lời chào và `break`.

## 3. Số phép cộng của bản cũ

- `slow_total(output, first, last)`: cộng `last - first + 1` lần ($O(n)$).
- `slow_best(output, k)`: có `n - k + 1` kỳ, mỗi kỳ cộng `k` lần -> tổng `k * (n - k + 1)` phép cộng ($O(n \cdot k)$, xấu nhất $O(n^2)$ khi $k \approx n/2$).
- `slow_report(output, requests)`: với $m$ yêu cầu, tổng chi phí có thể lên tới $O(m \cdot n^2)$.

## 4. Thiết kế bản mới và Big-O

- **Dựng mảng cộng dồn `build_prefix(output)`:** `prefix[0] = 0`, `prefix[i] = output[0] + ... + output[i - 1]` ($O(n)$).
- **Công thức hai ô:**
  - Với yêu cầu `T first last` (`fast_total`): `prefix[last] - prefix[first - 1]` ($O(1)$, không có vòng lặp).
  - Với yêu cầu `K k` (`fast_best`): duyệt `start` từ `1` đến `n - k + 1`, mỗi kỳ tính `prefix[start + k - 1] - prefix[start - 1]` ($O(n)$).
- **Vì sao dựng mảng cộng dồn ngoài vòng lặp yêu cầu:** Mảng `output` không đổi trong cả loạt yêu cầu, nên chỉ cần dựng `prefix` **một lần** ($O(n)$) rồi dùng chung cho mọi yêu cầu. Nếu dựng lại trong mỗi yêu cầu thì tốn $O(m \cdot n)$.
- **Big-O của `fast_report`:** $O(n + q_T + q_K \cdot n)$, với 300.000 ngày và 100.000 yêu cầu chạy dưới 3 giây.

## 5. Vì sao cùng kết quả

- `prefix[last] - prefix[first - 1]` bằng đúng tổng `output[first - 1] + ... + output[last - 1]` như `slow_total`.
- `fast_best` duyệt `start` tăng dần từ `1` đến `n - k + 1` và chỉ cập nhật khi `total > best[1]` (dấu `>` nghiêm ngặt), nên khi bằng nhau luôn giữ kỳ sớm nhất giống hệt `slow_best`.

## 6. Số đo bản cũ và bản mới

Phiên bản Python, máy đo: Python 3.14.6, Apple M3 Pro, macOS 26.7.3.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 2000 | 45.4 | 0.19 |
| 4000 | 170.2 | 0.35 |
| 8000 | 654.9 | 0.71 |

- **Tỉ lệ thời gian khi `n` gấp đôi:** Bản cũ tăng khoảng **3.8–3.9 lần** ($O(n^2)$ do có 2 yêu cầu `K` với $k = n/4, n/2$), còn bản mới tăng khoảng **1.8–2.0 lần** ($O(n)$).

## 7. Nghiên cứu mở rộng: itertools.accumulate (nguồn đã đọc)

- **Tìm hiểu:** `itertools.accumulate(iterable, initial=0)` (có từ Python 3.8) tính tổng tích lũy bằng vòng lặp viết bằng C, thêm `0` ở đầu khi truyền `initial=0`, nên `list(accumulate(output, initial=0))` cho kết quả giống hệt `build_prefix(output)`.
- **Số đo trên `nghien_cuu.py`:**
  - `n = 10.000`: `build_prefix = 0.26 ms` | `accumulate = 0.20 ms`
  - `n = 100.000`: `build_prefix = 2.33 ms` | `accumulate = 1.85 ms`
  - `n = 1.000.000`: `build_prefix = 22.73 ms` | `accumulate = 19.83 ms`
- **Khi nào dùng hàm thư viện vs tự viết:** Dùng `itertools.accumulate` trong sản phẩm thực tế vì ngắn gọn và nhanh hơn nhờ cài đặt bằng C; tự viết vòng lặp khi học thuật toán hoặc cần lồng thêm logic tùy biến trong từng bước.
- **Nguồn đã đọc:** Python Standard Library Documentation — `itertools.accumulate`: https://docs.python.org/3/library/itertools.html#itertools.accumulate
