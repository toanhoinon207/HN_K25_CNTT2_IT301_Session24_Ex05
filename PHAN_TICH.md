# Phân tích và thiết kế: ghép phụ kiện theo ngân sách FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `make_catalog()` | Không có | Danh sách phụ kiện dạng tuple `(giá, mã, tên)`, đã sắp xếp tăng dần theo `(giá, mã)` | Không có |
| `money(value)` | `value`: số nguyên | Số tiền có dấu chấm phân cách hàng nghìn, ví dụ `150.000đ` | Không có |
| `check_amount(text)` | `text`: chuỗi số tiền | Trả về số nguyên nếu từ 1.000đ đến 50.000.000đ | `Số tiền phải là số nguyên từ 1000 đến 50000000` |
| `exact_pair(catalog, budget)` | `catalog`: list tuple; `budget`: số nguyên | Trả về `(cặp phụ kiện, số bước)` nếu có hai món có tổng đúng ngân sách | Trả về `(None, số bước)` nếu không tìm thấy |
| `closest_pair(catalog, budget)` | `catalog`: list tuple; `budget`: số nguyên | Trả về cặp hai món có tổng lớn nhất nhưng không vượt ngân sách | Trả về `None` nếu không có hai món phù hợp |
| `add_item(catalog, codes, price_text, code, name)` | Danh sách phụ kiện, tập mã, giá dạng chuỗi, mã và tên dạng chuỗi | Thêm phụ kiện vào đúng vị trí và trả về `(item, vị trí)` | Giá không hợp lệ; mã không đúng dạng `FS` và 3 chữ số; mã bị trùng; tên rỗng hoặc dài quá 40 ký tự |
| `main()` | Người dùng nhập lựa chọn menu từ 1 đến 5 và dữ liệu tương ứng | Xem danh mục, ghép phụ kiện, thêm phụ kiện hoặc thoát | `Lỗi: <thông báo>` hoặc `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh mục phụ kiện bằng `make_catalog()`.
2. Tạo tập `codes` chứa mã của tất cả phụ kiện hiện có để kiểm tra mã trùng.
3. Hiển thị menu và nhận lựa chọn của người dùng.
4. Xử lý theo lựa chọn:
   - **Chọn 1:** Duyệt danh mục và in mã, tên, giá từng phụ kiện.
   - **Chọn 2:** Nhập ngân sách, kiểm tra bằng `check_amount()`, gọi `exact_pair()` để tìm hai món có tổng đúng ngân sách.
   - **Chọn 3:** Nhập ngân sách, kiểm tra hợp lệ, gọi `closest_pair()` để tìm cặp có tổng lớn nhất nhưng không vượt ngân sách.
   - **Chọn 4:** Nhập giá, mã, tên; gọi `add_item()` để kiểm tra và thêm phụ kiện vào danh mục.
   - **Chọn 5:** In số lượng phụ kiện hiện có và kết thúc chương trình.
5. Nếu người dùng nhập lựa chọn khác từ 1 đến 5, in thông báo lựa chọn không hợp lệ.

## 3. Các bước, lưu đồ của `exact_pair`; chạy tay

### Ý tưởng thuật toán

Vì danh mục đã được sắp xếp tăng dần theo giá, ta sử dụng **hai con trỏ**:

- `lo`: bắt đầu ở phụ kiện có giá thấp nhất.
- `hi`: bắt đầu ở phụ kiện có giá cao nhất.
- Tính `total = catalog[lo][0] + catalog[hi][0]`.
- So sánh tổng với ngân sách:
  - Nếu bằng ngân sách: tìm thấy cặp, trả về kết quả.
  - Nếu nhỏ hơn ngân sách: tăng `lo` để chọn món đắt hơn.
  - Nếu lớn hơn ngân sách: giảm `hi` để chọn món rẻ hơn.
- Lặp lại khi `lo < hi`, đảm bảo không ghép một món với chính nó.

### Mã giả

```text
exact_pair(catalog, budget):
    lo = 0
    hi = độ dài catalog - 1
    steps = 0

    while lo < hi:
        total = giá món lo + giá món hi
        steps = steps + 1

        if total == budget:
            trả về (cặp món, steps)

        if total < budget:
            lo = lo + 1
        else:
            hi = hi - 1

    trả về (None, steps)