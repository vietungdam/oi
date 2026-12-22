"""Chuong trinh menu CLI cho he thong hang cho pha che The Coffee House."""

from hang_cho_pha import (
    add_order,
    benchmark_sorts,
    format_benchmark_table,
    format_queue,
    make_orders,
    serve_next_order,
)


def print_menu():
    """In menu chinh."""
    print("===== THE COFFEE HOUSE - HÀNG CHỜ PHA CHẾ =====")
    print("1. Xem hàng chờ")
    print("2. Nhận đơn")
    print("3. Pha xong đơn sớm nhất")
    print("4. Đo hai cách xếp")
    print("5. Thoát")


def main():
    """Vong lap chinh cua chuong trinh."""
    orders = make_orders()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(format_queue(orders))
            print()
        elif choice == "2":
            raw_order_id = input("Mã đơn: ")
            raw_time = input("Giờ đặt (HH:MM): ")
            raw_drink = input("Món: ")
            try:
                order_id = add_order(orders, raw_order_id, raw_time, raw_drink)
                print(f"Đã nhận {order_id}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
            print()
        elif choice == "3":
            try:
                order_id, order_time, drink = serve_next_order(orders)
                print(f"Mời nhận {order_id}: {drink} (đặt lúc {order_time})")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
            print()
        elif choice == "4":
            results = benchmark_sorts((1000, 2000, 4000))
            print(format_benchmark_table(results))
            print()
        elif choice == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")
            print()


if __name__ == "__main__":
    main()
