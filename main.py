from danh_sach_den import (
    make_blacklist, check_transaction, add_account, check_batch,
    benchmark_lookup
)


def main():
    blacklist = make_blacklist()

    while True:
        print("\n===== VIETINBANK - CẢNH BÁO TÀI KHOẢN =====")
        print("1. Kiểm tra giao dịch")
        print("2. Thêm tài khoản cảnh báo")
        print("3. Kiểm tra một lô tài khoản")
        print("4. Đo tra cứu list và set")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            account = input("Tài khoản nhận: ")
            money = input("Số tiền: ")
            try:
                print(check_transaction(blacklist, account, money))
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            account = input("Tài khoản: ")
            try:
                add_account(blacklist, account)
                print("Đã thêm tài khoản cảnh báo.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            raw_accounts = input("Danh sách tài khoản: ")
            try:
                count, total, blocked = check_batch(blacklist, raw_accounts)
                print(f"Bị chặn: {count}/{total}")
                if blocked:
                    print("Tài khoản bị chặn: " + ", ".join(blocked))
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("n | list (ms) | set (ms)")
            for size, list_ms, set_ms in benchmark_lookup():
                print(f"{size} | {list_ms:.2f} | {set_ms:.2f}")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lỗi: Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
