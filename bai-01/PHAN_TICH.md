# Phân tích lỗi: công cụ chạy bảng test

## 1. Chạy tay mã hiện tại trên bảng năm dòng

| number | Tham số | Hàm trả | Mong đợi | Dòng được ghi |
|---|---|---|---|---|
| 0 | `["A1"]`, `"A1"` | 0 | 0 | dòng 0: đạt |
| 1 | `SHELF`, `"A1"` | 0 | 0 | dòng 1: đạt |
| 2 | `SHELF`, `"D4"` | None | 3 | dòng 2: không đạt, trả None, mong đợi 3 |
| 3 | `SHELF`, `"B2"` | 1 | 1 | dòng 3: đạt |
| 4 | `SHELF`, `"Z9"` | None | None | dòng 4: đạt |

Trên mã hiện tại, vòng lặp kết thúc ở số 2 (đếm từ 0) vì dòng D4 không đạt làm lệnh `break` thoát; các dòng B2 và Z9 không chạy.

## 2. Lỗi dừng ở dòng không đạt đầu tiên

Lệnh `break` trong nhánh `else` làm thoát vòng lặp ngay khi gặp dòng không đạt, trái B4 và yêu cầu “một dòng không đạt không che các dòng sau”.

## 3. Lỗi đánh số dòng

`enumerate(cases)` bắt đầu ở 0. Phải bắt đầu bằng `enumerate(cases, 1)` để ghi dòng 1 trở đi.

## 4. Lỗi khi hàm đang kiểm thử báo lỗi

Dòng `([], "A1")` làm `find_product_v1` thực thi `codes[0]`, ở dòng `if codes[0] == code`, và danh sách rỗng sinh ra `IndexError`. Sau khi bắt ngoại lệ, `run_table` ghi `dòng 1: lỗi IndexError`.

## 5. Dòng tổng kết

Sau khi bỏ `break`, số đạt không thể dùng `len(lines) - failed` nữa, vì `lines` có thể chứa thông báo lỗi. Với bảng sáu dòng: dòng 1 lỗi, dòng 2 đạt, dòng 3 đạt, dòng 4 không đạt, dòng 5 đạt, dòng 6 đạt; tổng là `2 failed, 4 passed`. Phải tính bằng `len(cases) - failed`.

## 6. Hai dòng không đạt nói gì về find_product_v1

- Dòng 1 bảng sáu dòng thuộc nhóm biên rỗng: `find_product_v1` truy cập `codes[0]` rồi sinh `IndexError`, nên không xử lý list rỗng.
- Dòng 4 thuộc nhóm biên cuối: thuật toán dùng `lo < hi` thay vì `lo <= hi`, nên bỏ sót phần tử cuối `D4` và trả `None`.

## 7. Bảng thử cho run_table

| Bảng | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` | `["0 failed, 0 passed"]` | Đã tự chạy, khớp mong đợi |
| Mọi dòng đạt: `[((SHELF, "A1"), 0), ((SHELF, "B2"), 1), ((SHELF, "D4"), 3)]` | `["dòng 1: đạt", "dòng 2: đạt", "dòng 3: đạt", "0 failed, 3 passed"]` | Đã tự chạy, khớp mong đợi |
| Mọi dòng không đạt: `[((SHELF, "A1"), 99), ((SHELF, "B2"), 98)]` | `["dòng 1: không đạt, trả 0, mong đợi 99", "dòng 2: không đạt, trả 1, mong đợi 98", "2 failed, 0 passed"]` | Đã tự chạy, khớp mong đợi |
| Có lỗi ở giữa: dùng `(0,)` sinh `ZeroDivisionError`, dòng đạt và dòng lỗi | `["dòng 1: lỗi ZeroDivisionError", "dòng 2: đạt", "1 failed, 1 passed"]` | Đã tự chạy, khớp mong đợi |
| Kết quả là chuỗi: `str.upper, ("sp01",)`, mong đợi `"SP02"` | `["dòng 1: không đạt, trả 'SP01', mong đợi 'SP02'", "1 failed, 0 passed"]` | Đã tự chạy, khớp mong đợi |

| Bảng | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| | | |
