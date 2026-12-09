"""Chương trình CLI quản lý danh sách đặt cọc trước CellphoneS."""

from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Lặp menu cho đến khi người dùng chọn thoát."""
    customers = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("1. Toàn bộ  2. Một trang 3 khách")
            view_choice = input("Chọn cách xem: ").strip()

            if view_choice == "1":
                print(customers.to_text())
                print(f"Tổng: {customers.count()} khách")
            elif view_choice == "2":
                start_text = input("Từ vị trí: ")
                try:
                    for position, code in page(customers, start_text):
                        print(f"{position}. {code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            code_text = input("Mã khách: ")
            try:
                code, position = deposit(customers, code_text)
                print(f"Đã nhận cọc của {code}, vị trí {position}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            code_text = input("Mã khách: ")
            position_text = input("Vị trí muốn chèn: ")
            try:
                code, position = prioritize(customers, code_text, position_text)
                print(f"Đã chèn {code} vào vị trí {position}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            position_text = input("Vị trí cần hủy: ")
            try:
                code, position = cancel_at(customers, position_text)
                print(f"Đã hủy suất của {code} (vị trí {position}).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
