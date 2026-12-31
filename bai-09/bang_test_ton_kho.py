"""Bảng test cho hàm lọc hàng sắp hết trên KiotViet, và công cụ đánh giá một bảng test."""

GROUPS = ["rỗng", "một phần tử", "có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]


def low_stock(stock, threshold):
    """Có sẵn. Bản đúng: list mã hàng có tồn nhỏ hơn threshold, theo mã tăng dần; stock là list (mã, tồn)."""
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v1(stock, threshold):
    """Có sẵn. Bản lỗi 1."""
    return sorted(code for code, quantity in stock if quantity <= threshold)


def low_stock_v2(stock, threshold):
    """Có sẵn. Bản lỗi 2."""
    return [code for code, quantity in stock if quantity < threshold]


def low_stock_v3(stock, threshold):
    """Có sẵn. Bản lỗi 3."""
    if min(quantity for code, quantity in stock) >= threshold:
        return []
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v4(stock, threshold):
    """Có sẵn. Bản lỗi 4."""
    return sorted(code for code, quantity in stock if 0 < quantity < threshold)


BUGGY = [low_stock_v1, low_stock_v2, low_stock_v3, low_stock_v4]
WEAK = [(([("SP01", 2), ("SP02", 9)], 5), ["SP01"]), (([("SP01", 1), ("SP02", 3), ("SP03", 8)], 4), ["SP01", "SP02"])]

CASES = [
    (([], 5), []),  # rỗng; bắt bản lỗi 3
    (([("A", 1)], 5), ["A"]),  # một phần tử
    (([("A", 5)], 5), []),  # không tồn tại, đúng ngưỡng; bắt bản lỗi 1
    (([("C", 7), ("B", 1), ("A", 0)], 5), ["A", "B"]),  # đảo ngược, tồn 0; bắt bản lỗi 2 và 4
    (([("C", 6), ("B", 6), ("A", 6)], 5), []),  # có trùng, đảo ngược, không tồn tại
]


def groups_of(case):
    """Các nhóm biên mà một dòng ((stock, threshold), expected) thuộc về, theo thứ tự của GROUPS."""
    (stock, threshold), expected = case
    result = []

    if not stock:
        result.append("rỗng")
    if len(stock) == 1:
        result.append("một phần tử")
    quantities = [quantity for _, quantity in stock]
    if len(set(quantities)) < len(quantities):
        result.append("có trùng")
    if len(stock) >= 2:
        codes = [code for code, _ in stock]
        if codes == sorted(codes) or codes == sorted(codes, reverse=True):
            result.append("đã xếp hoặc đảo ngược")
    if stock and not expected:
        result.append("không tồn tại")
    return result


def missing_groups(cases):
    """Các nhóm biên chưa có dòng nào trong bảng, theo thứ tự của GROUPS."""
    present = set()
    for case in cases:
        present.update(groups_of(case))
    return [group for group in GROUPS if group not in present]


def first_kill(cases, func):
    """Số thứ tự (từ 1) của dòng đầu tiên làm func trả khác kết quả mong đợi hoặc báo lỗi; không có thì None."""
    for number, ((stock, threshold), expected) in enumerate(cases, 1):
        stock_copy = list(stock)
        try:
            actual = func(stock_copy, threshold)
        except Exception:
            return number
        if actual != expected:
            return number
    return None


def table_report(cases, reference, buggy):
    """Các dòng đánh giá bảng test: bản đúng, nhóm còn thiếu, từng bản lỗi bị bắt ở dòng nào."""
    lines = []
    wrong_line = first_kill(cases, reference)
    if wrong_line is None:
        lines.append(f"{len(cases)} dòng, bản đúng: đạt cả")
    else:
        lines.append(f"{len(cases)} dòng, bản đúng: sai ở dòng {wrong_line}")

    missing = missing_groups(cases)
    lines.append("nhóm còn thiếu: " + ("không" if not missing else ", ".join(missing)))

    for number, func in enumerate(buggy, 1):
        kill_line = first_kill(cases, func)
        if kill_line is None:
            lines.append(f"bản lỗi {number}: LỌT")
        else:
            lines.append(f"bản lỗi {number}: bị bắt ở dòng {kill_line}")
    return lines


if __name__ == "__main__":
    print("Bảng của đồng nghiệp:")
    for line in table_report(WEAK, low_stock, BUGGY):
        print(" ", line)
    print("Bảng của bạn:")
    for line in table_report(CASES, low_stock, BUGGY):
        print(" ", line)
