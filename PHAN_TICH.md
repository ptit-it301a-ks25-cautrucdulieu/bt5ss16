# PHÂN TÍCH – Bài 5: VietinBank Account Watchlist CLI

## 1. Cấu trúc dữ liệu và chức năng

Danh sách cảnh báo được lưu bằng `set` vì yêu cầu tra cứu nhanh. Dữ liệu đầu vào được chuẩn hóa bằng cách bỏ dấu cách và dấu gạch trước khi kiểm tra.

| Chức năng | Input | Output |
|---|---|---|
| Kiểm tra giao dịch | Số tài khoản, số tiền nguyên >= 10.000 | Thông báo CHẶN hoặc Cho phép |
| Thêm cảnh báo | Số tài khoản | Thêm vào set nếu chưa tồn tại |
| Kiểm tra lô | Các số cách nhau dấu phẩy | Số bị chặn/tổng và danh sách bị chặn theo thứ tự nhập |
| Đo hiệu năng | n = 10.000, 20.000, 40.000 | Bảng thời gian list/set |
| Thoát | Lựa chọn 5 | Kết thúc |

## 2. Trường hợp biên

- `1903 5566 7788` và `1903-5566-7788` đều chuẩn hóa thành `190355667788`.
- Tài khoản rỗng, có chữ cái hoặc sau chuẩn hóa có ít hơn 9/nhiều hơn 14 chữ số: báo `Số tài khoản phải gồm 9 đến 14 chữ số`.
- Tiền âm, dưới 10.000, có phần thập phân hoặc không phải số nguyên: báo `Số tiền phải là số nguyên từ 10000 trở lên`.
- Thêm tài khoản đã có, kể cả khác cách viết: báo `Tài khoản đã có trong danh sách cảnh báo`.
- Lô được kiểm tra theo thứ tự nhập; số trùng trong lô vẫn được tính theo từng lần xuất hiện.
- Lô lớn: mỗi phép kiểm tra membership trên set có thời gian trung bình O(1), do đó 100.000 phần tử không cần quét toàn bộ danh sách cảnh báo.

## 3. Luồng xử lý

1. Khởi tạo set cảnh báo.
2. In menu, nhận lựa chọn.
3. Chuẩn hóa và xác thực dữ liệu trước khi xử lý.
4. Dùng `in` trên set để kiểm tra giao dịch hoặc từng phần tử trong lô.
5. Khi đo, dựng list, set và danh sách truy vấn trước khi bắt đầu tính giờ.
6. Bắt lỗi dữ liệu, in đúng thông báo rồi quay lại menu.

## 4. Big-O

Gọi `n` là số tài khoản trong danh sách cảnh báo và `q` là số tài khoản cần tra:
- `account in list`: trường hợp xấu nhất O(n) cho một lần tra; q lần là O(q × n).
- `account in set`: trung bình O(1) cho một lần tra; q lần là O(q).
- Thêm vào set: trung bình O(1).
- Chuẩn hóa một số tài khoản: O(L), với L là độ dài chuỗi đầu vào.

Vì vậy khi n tăng gấp đôi, thời gian list thường tăng gần gấp đôi trong trường hợp xấu nhất; thời gian set thường gần như không đổi (có thể dao động do hệ thống và bộ nhớ).

## 5. Đo hiệu năng và kết luận

Số đo tham khảo được ghi nhận trong môi trường tạo bài; khi chấm, có thể chạy lại chức năng 4 trên máy của bạn để có số đo riêng. Chương trình sử dụng `timeit`, mỗi kích thước gồm 2.000 truy vấn không tồn tại (trường hợp xấu nhất của list). Dữ liệu list/set và truy vấn được tạo bên ngoài vùng tính giờ, nên phép đo chỉ bao gồm các lần kiểm tra membership.

| n | list (ms) | set (ms) |
|---:|---:|---:|
| 10.000 | 206.63 | 2.05 |
| 20.000 | 427.39 | 0.35 |
| 40.000 | 643.78 | 0.40 |

**Kết luận gửi ban quản lý:** Với số lượng tài khoản cảnh báo lớn và tần suất tra cứu cao, nên dùng `set` thay cho `list`. Set có chi phí bộ nhớ lớn hơn nhưng giảm đáng kể thời gian tra cứu, đặc biệt khi số lượng tài khoản tăng.
