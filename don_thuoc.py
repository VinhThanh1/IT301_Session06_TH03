"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái MOI vào cuối; kiểm tra mã đơn và số tiền."""
    normalized_code = code.strip().upper()

    # Mã gồm tiền tố PC và đúng bốn chữ số.
    if len(normalized_code) != 6 or normalized_code[:2] != "PC" or not normalized_code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    # Chỉ chấp nhận số nguyên dương.
    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    new_order = [normalized_code, "MOI", amount]
    orders.append(new_order)
    return new_order


def cancel_order(orders, code):
    """Hủy tất cả đơn cùng mã đang ở trạng thái MOI."""
    normalized_code = code.strip().upper()
    cancelled = 0

    for order in orders:
        if order[0] == normalized_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled += 1

    if cancelled == 0:
        raise ValueError(f"Không có đơn {normalized_code} đang chờ")

    return cancelled


def compact(orders):
    """Dồn đơn MOI lên đầu, giữ thứ tự; trả về số đơn MOI và số lần gán vào list."""
    write_index = 0
    assignments = 0
    cancelled_orders = []

    # Chỉ duyệt vùng dữ liệu ban đầu một lần; lưu tham chiếu đơn HUY tạm thời.
    for read_index in range(len(orders)):
        current_order = orders[read_index]
        if current_order[1] == "MOI":
            if write_index != read_index:
                orders[write_index] = current_order
                assignments += 1
            write_index += 1
        else:
            cancelled_orders.append(current_order)

    kept_count = write_index

    # Ghi các đơn HUY vào vùng cuối của chính list ban đầu.
    for cancelled_order in cancelled_orders:
        orders[write_index] = cancelled_order
        assignments += 1
        write_index += 1

    return kept_count, assignments


def drop_cancelled(orders):
    """Bỏ đơn HUY tại chỗ bằng cách dồn đơn MOI rồi cắt đuôi một lần."""
    original_length = len(orders)
    write_index = 0

    for read_index in range(original_length):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1

    removed = original_length - write_index
    del orders[write_index:]
    return removed


def merge_duplicates(orders):
    """Gộp mã đơn trùng liền nhau, giữ phần tử đầu mỗi nhóm."""
    original_length = len(orders)
    if original_length == 0:
        return 0

    write_index = 1
    for read_index in range(1, original_length):
        if orders[read_index][0] != orders[write_index - 1][0]:
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1

    removed = original_length - write_index
    del orders[write_index:]
    return removed


def reverse_in_place(orders):
    """Đảo thứ tự tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa."""
    left_index = 0
    right_index = len(orders) - 1

    while left_index < right_index:
        orders[left_index], orders[right_index] = orders[right_index], orders[left_index]
        left_index += 1
        right_index -= 1
