
"""Chương trình CLI quản lý mẫu in Sapo."""

from mau_in import (
    make_templates,
    add_template,
    check_template,
    is_balanced,
)


def show_templates(templates):
    print("\n--- DANH SÁCH MẪU IN ---")

    for index, template in enumerate(templates, start=1):
        print(f"{index}. {template}")


def add_new_template(templates):
    print("\n--- THÊM MẪU IN ---")
    text = input("Nhập mẫu in: ")

    try:
        add_template(templates, text)
        print(f"Đã thêm mẫu {len(templates)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def check_template_input():
    print("\n--- KIỂM TRA MẪU IN ---")
    print("1. Kiểm tra hợp lệ")
    print("2. Hiển thị lỗi chi tiết")

    choice = input("Lựa chọn: ")

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    text = input("Nhập mẫu in cần kiểm tra: ")

    if choice == "1":
        if is_balanced(text):
            print("Hợp lệ")
        else:
            print("Không hợp lệ")

    else:
        error = check_template(text)

        if error is None:
            print("Hợp lệ")
        else:
            print(error)


def main():
    templates = make_templates()

    while True:
        print("\n========== SAPO PRINT TEMPLATE ==========")
        print("1. Xem danh sách mẫu in")
        print("2. Thêm mẫu in")
        print("3. Kiểm tra mẫu in")
        print("4. Thoát")

        try:
            choice = int(input("Lựa chọn của bạn: "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
            continue

        if choice == 1:
            show_templates(templates)

        elif choice == 2:
            add_new_template(templates)

        elif choice == 3:
            check_template_input()

        elif choice == 4:
            print("Đã lưu các mẫu in. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()