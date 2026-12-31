# Phân tích và thiết kế: bảng test cho hàm lọc hàng sắp hết

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `groups_of` | một dòng `((stock, threshold), expected)` | list tên nhóm theo thứ tự `GROUPS` | Một dòng có thể thuộc nhiều nhóm hoặc không thuộc nhóm nào |
| `missing_groups` | bảng các dòng | list nhóm chưa xuất hiện theo thứ tự `GROUPS` | bảng rỗng => cả năm nhóm |
| `first_kill` | bảng và hàm | số dòng 1-based đầu tiên bị sai hoặc báo lỗi; không có => `None` | hàm sửa data phải dùng bản sao, hàm báo lỗi không làm dừng |
| `table_report` | bảng, hàm đúng, list hàm lỗi | bốn/số bản lỗi theo chuỗi quy định | bảng sai ghi `sai ở dòng k`; thiếu nhóm ghi `không` nếu không thiếu |

## 2. Bốn bản lỗi

| Bản lỗi | Dòng lệnh sai | Nhóm biên | Dữ liệu nhỏ nhất làm lộ lỗi | Kết quả sai / kết quả đúng |
|---|---|---|---|---|
| 1 | `if quantity <= threshold` | đúng ngưỡng | `[("A", 5)]`, ngưỡng `5`, đúng trả `[]` | v1 trả `["A"]` |
| 2 | thiếu `sorted(...)` | đảo ngược/không xếp | `[("B", 1), ("A", 1)]`, ngưỡng `5` | v2 trả `["B", "A"]`; đúng `["A", "B"]` |
| 3 | `min(...)` với stock rỗng | rỗng | `[]`, ngưỡng `5` | v3 báo `ValueError` |
| 4 | `0 < quantity < threshold` | tồn 0 | `[("A", 0)]`, ngưỡng `5` | v4 trả `[]`; đúng `["A"]` |

## 3. Thiết kế bảng CASES

| Dòng | stock, threshold | Kết quả mong đợi (tính tay) | Nhóm biên | Bắt bản lỗi |
|---|---|---|---|---|
| 1 | `[]`, `5` | `[]` | rỗng | 3 |
| 2 | `[("A", 1)]`, `5` | `["A"]` | một phần tử | không bắt trực tiếp |
| 3 | `[("A", 5)]`, `5` | `[]` | không tồn tại, đúng ngưỡng | 1 |
| 4 | `[("C", 7), ("B", 1), ("A", 0)]`, `5` | `["A", "B"]` | đảo ngược, tồn 0 | 2 và 4 |
| 5 | `[("C", 6), ("B", 6), ("A", 6)]`, `5` | `[]` | có trùng, đảo ngược, không tồn tại | bổ sung lực phủ |

## 4. Giải thuật first_kill và lưu đồ

**B1.** Duyệt các dòng, đánh số từ 1.

**B2.** Lấy bản sao của `stock` để hàm đang thử không làm hỏng bảng.

**B3.** Gọi `func(stock_copy, threshold)` trong khối bắt ngoại lệ.

**B4.** Nếu hàm báo lỗi hoặc kết quả khác `expected`, trả số dòng hiện tại.

**B5.** Sau khi duyệt hết mọi dòng mà không gặp sai/lỗi, trả `None`.

Lưu đồ: B1 → B2 → B3 → nếu sai/lỗi thì trả số dòng; nếu đúng thì còn dòng? → quay B1; hết bảng → `None`.
