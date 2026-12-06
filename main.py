"""Chương trình menu dòng lệnh tiền điện tổ dân phố. Chạy: python main.py"""

from tien_dien import (
    TIERS,
    bill,
    breakdown,
    make_customers,
    money,
    top_user,
    total_bill,
    update_reading,
    usage,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def _print_all_customers(customers, index=0):
    """In danh sách tất cả các hộ bằng đệ quy."""
    if index >= len(customers):
        return
    customer = customers[index]
    kwh = usage(customer)
    amount = bill(kwh, TIERS)
    print(f"{customer[0]} | {customer[1]} | {kwh} kWh | {money(amount)}")
    _print_all_customers(customers, index + 1)


def _print_breakdown_items(items, index=0):
    """In chi tiết từng bậc bằng đệ quy."""
    if index >= len(items):
        return
    level, kwh, cost = items[index]
    print(f"Bậc {level}: {kwh} kWh = {money(cost)}")
    _print_breakdown_items(items, index + 1)


def _find_customer(customers, code, index=0):
    """Tìm hộ theo mã không phân biệt chữ hoa/thường bằng đệ quy."""
    if index >= len(customers):
        return None
    if customers[index][0].strip().upper() == code:
        return customers[index]
    return _find_customer(customers, code, index + 1)


def view_menu(customers):
    """Chức năng 1, menu phụ: 1 mọi hộ "<mã> | <tên> | <kWh> kWh | <tiền>"; 2 chi tiết từng bậc của một hộ."""
    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        _print_all_customers(customers)
    elif sub_choice == "2":
        code = input("Mã khách hàng: ").strip().upper()
        customer = _find_customer(customers, code)
        if customer is None:
            print(f"Lỗi: Không có khách hàng {code}")
            return
        kwh = usage(customer)
        if kwh == 0:
            print("Tháng này không dùng điện.")
            return
        _print_breakdown_items(breakdown(kwh, TIERS))
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    customers = make_customers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(customers)
        elif choice == "2":
            code = input("Mã khách hàng: ").strip()
            reading_text = input("Chỉ số mới: ").strip()
            try:
                updated = update_reading(customers, code, reading_text)
                kwh = usage(updated)
                print(f"Đã ghi {updated[0]}: {kwh} kWh, {money(bill(kwh, TIERS))}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            total = total_bill(customers, TIERS)
            print(f"Tổng tiền điện cả tổ: {money(total)}")
        elif choice == "4":
            top_customer = top_user(customers)
            if top_customer is None:
                print("Chưa có dữ liệu hộ dân.")
            else:
                print(f"Dùng nhiều nhất: {top_customer[0]} - {top_customer[1]} ({usage(top_customer)} kWh)")
        elif choice == "5":
            print("Đã chốt sổ ghi điện. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
    