import random
import re
import timeit


def make_blacklist():
    """Danh sách cảnh báo mẫu."""
    return {
        "190355667788",
        "190355667789",
        "123456789012",
        "987654321",
    }


def make_money():
    """Các mức tiền mẫu dùng khi kiểm thử."""
    return [500000, 2000000, 100000, 1500000]


def normalize_account(account):
    clean_account = account.replace(" ", "").replace("-", "")
    if not clean_account.isdigit() or not 9 <= len(clean_account) <= 14:
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")
    return clean_account


def validate_money(raw_money):
    try:
        money = int(raw_money)
    except (TypeError, ValueError):
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    if str(raw_money).strip() != str(money) or money < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    return money


def check_transaction(blacklist, account, raw_money):
    clean_account = normalize_account(account)
    money = validate_money(raw_money)
    if clean_account in blacklist:
        return f"CHẶN: tài khoản {clean_account} nằm trong danh sách cảnh báo"
    return f"Cho phép chuyển {money:,}đ tới {clean_account}".replace(",", ".")


def add_account(blacklist, account):
    clean_account = normalize_account(account)
    if clean_account in blacklist:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")
    blacklist.add(clean_account)
    return clean_account


def check_batch(blacklist, raw_accounts):
    accounts = [normalize_account(item.strip()) for item in raw_accounts.split(",")]
    blocked = [account for account in accounts if account in blacklist]
    return len(blocked), len(accounts), blocked


def benchmark_lookup():
    """Dựng dữ liệu ngoài vùng tính giờ; đo đúng các lần tra cứu."""
    query_count = 2000
    rows = []
    for size in (10000, 20000, 40000):
        accounts = [str(100000000 + number) for number in range(size)]
        account_set = set(accounts)
        # Tạo các khóa chắc chắn không nằm trong dữ liệu để đo trường hợp list xấu nhất.
        queries = [str(900000000000 + number) for number in range(query_count)]

        list_seconds = timeit.timeit(
            lambda: [query in accounts for query in queries], number=1
        )
        set_seconds = timeit.timeit(
            lambda: [query in account_set for query in queries], number=1
        )
        rows.append((size, list_seconds * 1000, set_seconds * 1000))
    return rows
