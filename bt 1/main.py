"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell, format_shelf


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    if shelf.size() == 0:
        print("Danh sách thuốc đang trống.")
    else:
        for i in range(shelf.size()):
            item = shelf.get(i)
            # 1. LC101 | Panadol Extra | 24 hộp
            print(f"{i + 1}. {format_shelf(item)} hộp")

    print(
        f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")


def create_input(shelf):
    code = input("Nhập mã thuốc: ")
    name = input("Nhập tên thuốc: ")
    qty_text = input("Nhập số hộp: ")

    code = code.strip().upper()
    name = name.strip()
    qty_text = qty_text.strip()

    if len(code) != 5 or code[:2] != "LC" or not code[2:].isdigit():
        print("Lỗi: Mã thuốc phải có dạng LC và 3 chữ số")
        return

    if not qty_text.isdigit() or int(qty_text) <= 0:
        print("Lỗi: Số hộp phải là số nguyên dương")
        return

    index = shelf.find(code)

    if index is None and name == "":
        print("Lỗi: Tên thuốc không được để trống")
        return

    action, item = receive(shelf, code, name, qty_text)

    if action == "thêm":
        print(f"Đã thêm mới {item[0]}: còn {item[2]} hộp.")
    else:
        print(f"Đã cộng thêm {item[0]}: còn {item[2]} hộp.")


def input_find(shelf):
    code = input("Nhập mã thuốc cần tìm: ")

    index = shelf.find(code)

    if index is None:
        print(f"Không có thuốc này (so sánh {shelf.checks} mã).")
    else:
        item = shelf.get(index)
        print(
            f"Vị trí {index + 1}: {item[1]}, còn {item[2]} hộp (so sánh {shelf.checks} mã).")


def input_sell(shelf):
    code = input("Nhập mã thuốc cần bán: ")
    qty_text = input("Nhập số hộp cần bán: ")

    code = code.strip().upper()
    qty_text = qty_text.strip()

    index = shelf.find(code)

    if index is None:
        print(f"Lỗi: Không có thuốc {code}")
        return

    if not qty_text.isdigit() or int(qty_text) <= 0:
        print("Lỗi: Số hộp phải là số nguyên dương")
        return

    drug = shelf.get(index)

    if int(qty_text) > drug[2]:
        print(f"Lỗi: Không đủ hàng: còn {drug[2]} hộp")
        return

    drug = sell(shelf, code, qty_text)
    print(f"Đã bán {qty_text} hộp {drug[0]}. Còn lại {drug[2]} hộp.")


def main():
    shelf = make_shelf()

    while True:
        show_menu()
        choice = input("Nhập lựa chọn: ")

        match choice:
            case '1':
                show_shelf(shelf)
            case '2':
                create_input(shelf)
            case '3':
                input_find(shelf)
            case '4':
                input_sell(shelf)
            case '5':
                print("Thoát")
                break
            case _:
                print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
