"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """In từng đơn và tổng số đơn; thông báo riêng nếu danh sách rỗng."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for index, order in enumerate(orders, start=1):
        print(f"{index}. {order[0]} | {order[1]} | {money(order[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Menu phụ dọn đơn: bỏ đơn hủy, gộp đơn trùng hoặc đảo danh sách."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        removed = drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
    elif choice == "2":
        removed = merge_duplicates(orders)
        print(f"Đã gộp {removed} đơn trùng. Còn {len(orders)} đơn.")
    elif choice == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính; lỗi nhập liệu không làm dừng chương trình."""
    orders = make_orders()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            try:
                code = input("Mã đơn: ")
                amount_text = input("Số tiền: ")
                add_order(orders, code, amount_text)
                print("Đã nhận đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                break
        elif choice == "3":
            try:
                code = input("Mã đơn: ")
                cancelled = cancel_order(orders, code)
                print(f"Đã hủy {cancelled} đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                break
        elif choice == "4":
            try:
                clean_menu(orders)
            except EOFError:
                break
        elif choice == "5":
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break
        elif choice == "":
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        else:
            try:
                int(choice)
                print("Lựa chọn không hợp lệ.")
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
