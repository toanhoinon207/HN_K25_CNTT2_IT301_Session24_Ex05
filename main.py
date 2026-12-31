"""Chương trình menu dòng lệnh ghép phụ kiện theo ngân sách FPT Shop. Chạy: python main.py"""
from ghep_phu_kien import make_catalog, money, check_amount, exact_pair, closest_pair, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - GHÉP PHỤ KIỆN THEO NGÂN SÁCH =====")
    print("1. Xem danh mục")
    print("2. Ghép vừa đúng ngân sách")
    print("3. Ghép sát ngân sách nhất")
    print("4. Thêm phụ kiện")
    print("5. Thoát")


def label(pair):
    """Có sẵn. "FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ)"."""
    return " + ".join("%s %s (%s)" % (code, name, money(price)) for price, code, name in pair)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()

    codes = set()
    for item in catalog:
        codes.add(item[1])

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for i in range(len(catalog)):
                price, code, name = catalog[i]
                print(f"{i + 1}. {code} | {name} | {money(price)}")

            print(f"Có {len(catalog)} phụ kiện")

        elif choice == "2":
            try:
                budget = check_amount(input("Ngân sách: "))
                pair, steps = exact_pair(catalog, budget)

                if pair is None:
                    print(f"{money(budget)}: không có hai món nào " f"vừa đúng, {steps} bước")
                else:
                    print(f"{money(budget)}: {label(pair)}, {steps} bước")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                budget = check_amount(input("Ngân sách: "))
                pair = closest_pair(catalog, budget)

                if pair is None:
                    print(f"{money(budget)}: không đủ mua hai món")
                else:
                    total = pair[0][0] + pair[1][0]
                    con_du = budget - total

                    print(f"{money(budget)}: {label(pair)}, " f"còn dư {money(con_du)}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            try:
                price_text = input("Giá phụ kiện: ")
                code = input("Mã phụ kiện: ")
                name = input("Tên phụ kiện: ")

                item, position = add_item(catalog, codes, price_text, code, name)

                print(f"Đã thêm {item[1]} ở vị trí {position + 1}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print(f"Danh mục có {len(catalog)} phụ kiện. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()