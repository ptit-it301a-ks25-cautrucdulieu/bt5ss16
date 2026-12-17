import subprocess
import sys
from danh_sach_den import (
    make_blacklist, normalize_account, check_transaction,
    add_account, check_batch, benchmark_lookup
)


def run_tests():
    blacklist = make_blacklist()
    assert normalize_account("1903 5566 7788") == "190355667788"
    assert normalize_account("1903-5566-7788") == "190355667788"
    assert check_transaction(blacklist, "1903 5566 7788", "500000").startswith("CHẶN:")
    assert check_transaction(blacklist, "0071000123457", "2000000") == "Cho phép chuyển 2.000.000đ tới 0071000123457"

    try:
        check_transaction(blacklist, "1903-5566", "100000")
        assert False
    except ValueError as error:
        assert str(error) == "Số tài khoản phải gồm 9 đến 14 chữ số"

    try:
        check_transaction(blacklist, "0071000123457", "5000")
        assert False
    except ValueError as error:
        assert str(error) == "Số tiền phải là số nguyên từ 10000 trở lên"

    try:
        add_account(blacklist, "1903-5566-7788")
        assert False
    except ValueError as error:
        assert str(error) == "Tài khoản đã có trong danh sách cảnh báo"
    print("1/4 - Kiểm tra nghiệp vụ và chuẩn hóa: ĐẠT")

    add_account(blacklist, "111222333")
    assert "111222333" in blacklist
    count, total, blocked = check_batch(blacklist, "190355667788, 0071000123457, 111222333")
    assert (count, total, blocked) == (2, 3, ["190355667788", "111222333"])
    print("2/4 - Thêm tài khoản và kiểm tra lô: ĐẠT")

    measurements = benchmark_lookup()
    assert [row[0] for row in measurements] == [10000, 20000, 40000]
    assert all(row[1] >= 0 and row[2] >= 0 for row in measurements)
    print("3/4 - Đo hiệu năng list/set: ĐẠT")

    script = (
        "1\n1903-5566\n100000\n"
        "1\n0071000123457\n5000\n"
        "2\n1903 5566 7788\n"
        "5\n"
    )
    result = subprocess.run(
        [sys.executable, "main.py"], input=script, text=True,
        capture_output=True, timeout=10
    )
    assert "Số tài khoản phải gồm 9 đến 14 chữ số" in result.stdout
    assert "Số tiền phải là số nguyên từ 10000 trở lên" in result.stdout
    assert "Tài khoản đã có trong danh sách cảnh báo" in result.stdout
    assert "Đã thoát chương trình." in result.stdout
    print("4/4 - Kiểm tra menu CLI và thông báo: ĐẠT")


if __name__ == "__main__":
    run_tests()
