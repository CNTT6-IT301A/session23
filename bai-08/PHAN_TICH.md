# Phân tích lỗi: công cụ phát hiện hàm sửa dữ liệu đầu vào

## 1. Chạy tay với ai_cheapest

| Thời điểm | before[0] | args[0] | Cùng một danh sách? |
|---|---|---|---|
| Sau dòng before = list(args) | `[30, 10, 20]` | `[30, 10, 20]` | Có |
| Sau lời gọi hàm | `[10, 20, 30]` | `[10, 20, 30]` | Có |

## 2. Lỗi bản chụp không phải bản sao

`before = list(args)` chỉ sao chép bộ tham số ngoài, còn `before[0]` trỏ tới chính `args[0]`. Khi hàm thay đổi danh sách, cả hai đều đổi. Phải sao chép từng giá trị dạng list bằng `list(value)` và dict bằng `dict(value)`.

## 3. Lỗi chỉ xét tham số thứ nhất

`return "giữ nguyên dữ liệu"` thụt trong vòng lặp nên hàm kết thúc ngay sau tham số đầu tiên. Phải để lệnh này sau vòng `for` để xét hết mọi tham số.

## 4. Lỗi đánh số

`enumerate(zip(...))` đếm từ 0. Phải dùng `enumerate(..., 1)` để tham số thứ nhất là 1.

## 5. Hàm báo lỗi

`ai_first([])` dừng vì ngoại lệ `IndexError` không được bắt. Sau sửa, công cụ bắt lỗi nhưng vẫn so dữ liệu và trả `giữ nguyên dữ liệu (hàm báo IndexError)`.
Ví dụ hàm vừa sửa dữ liệu vừa báo lỗi: `def drain(codes): while True: codes.pop()`; với `[1,2,3]` trả `sửa tham số thứ 1: [1, 2, 3] → [] (hàm báo IndexError)`.

## 6. Bốn hàm do AI viết

| Hàm | Có tác dụng phụ? | Dòng viết lại |
|---|---|---|
| `ai_cheapest` | Có | `return sorted(prices)[:k]` |
| `ai_merge` | Có | `return list(day_orders) + list(night_orders)` |
| `ai_restock` | Có | `updated = dict(stock); updated[code] = updated.get(code, 0) + quantity; return updated` |
| `ai_first` | Không | `return prices[0] if prices else prices` (không thay đổi semantics lỗi mẫu; ví dụ giữ nguyên) |

| Hàm | Có tác dụng phụ? | Dòng viết lại |
|---|---|---|
| | | |

## 7. ai_merge với ca đêm rỗng

`ai_merge([101,102], [])` không thay đổi `day_orders`, nên công cụ so `old == new` và báo giữ nguyên. Hàm có thể có tác dụng phụ, nhưng trong bộ dữ liệu cụ thể không kích hoạt tác dụng đó; test dữ liệu rỗng không chứng minh hàm không bao giờ sửa.

## 8. Bộ dữ liệu thử

| Lời gọi | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `move([7,8], [])` sửa tham số thứ hai | `sửa tham số thứ 2: [] → [7]` | Đã tự chạy, khớp mong đợi |
| `swap_first([1], [2])` sửa cả hai tham số | `sửa tham số thứ 1: [1] → [2]` | Đã tự chạy, khớp mong đợi |
| `drain([1,2,3])` sửa rồi báo lỗi | `sửa tham số thứ 1: [1, 2, 3] → [] (hàm báo IndexError)` | Đã tự chạy, khớp mong đợi |
| `len("SP01")`, `lambda: 5`, `max(3,9)` tham số không phải list | `giữ nguyên dữ liệu` | Đã tự chạy, khớp mong đợi |
| `sort_back([3,1,2])` sửa rồi trả lại như cũ | `giữ nguyên dữ liệu` | Đã tự chạy, khớp mong đợi |
