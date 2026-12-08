# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh sách | `orders` (list các đơn) | In từng đơn theo thứ tự, tiền có dấu chấm; in `Tổng: n đơn` | Danh sách rỗng: `Chưa có đơn nào.` |
| Nhận đơn | Mã đơn (str), số tiền (str) | Thêm `[mã chuẩn hóa, "MOI", số tiền]`; in `Đã nhận đơn.` | Mã sai: `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`; tiền không phải số nguyên dương: `Lỗi: Số tiền phải là số nguyên dương` |
| Hủy đơn | Mã đơn (str) | Chuyển tất cả đơn cùng mã đang `MOI` thành `HUY`; in `Đã hủy k đơn.` | Không có đơn chờ: `Lỗi: Không có đơn MÃ đang chờ` (mã được chuẩn hóa chữ hoa) |
| Bỏ đơn hủy | `orders` | Xóa mọi đơn `HUY` tại chỗ; in `Đã bỏ k đơn hủy. Còn n đơn.` | Danh sách rỗng hoặc không có đơn hủy: bỏ 0, không lỗi |
| Gộp đơn trùng | `orders` | Giữ đơn đầu của mỗi nhóm mã trùng liền nhau; in `Đã gộp k đơn trùng. Còn n đơn.` | Rỗng: bỏ 0; `A, B, A` không gộp |
| Đảo thứ tự | `orders` | Đảo danh sách tại chỗ; in `Đã đảo thứ tự danh sách.` | Rỗng hoặc một đơn: không lỗi |
| Thoát | Lựa chọn menu | In `Đã chốt danh sách đơn. Tạm biệt!` | Lựa chọn không phải số: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; số ngoài 1-5: `Lựa chọn không hợp lệ.`; menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Tạo danh sách ban đầu bằng `make_orders()`.
2. Lặp menu chính: lựa chọn 1 xem đơn; 2 nhận đơn; 3 hủy đơn; 4 mở menu dọn; 5 thoát.
3. Với nhận/hủy, lấy dữ liệu từ bàn phím và gọi hàm nghiệp vụ. Nếu có `ValueError`, in `Lỗi: ...` rồi quay lại menu.
4. Menu dọn gọi đúng một trong ba hàm `drop_cancelled`, `merge_duplicates`, `reverse_in_place`.
5. Các hàm nghiệp vụ chỉ xử lý dữ liệu, không đọc bàn phím và không in màn hình.

## 3. Chạy tay compact

Quy ước: `R` là chỉ số đọc, `W` là chỉ số ghi. Khi gặp `MOI`, chỉ gán `orders[W] = orders[R]` nếu `W != R`; khi gặp `HUY`, lưu tham chiếu vào vùng tạm `cancelled_orders` để không ghi đè dữ liệu chưa đọc. Sau lượt đọc, ghi hai đơn HUY vào cuối list gốc.

| R | W trước bước | Mã/trạng thái đọc | Thao tác | Các mã MOI đã dồn | Số lần gán vào list |
|---:|---:|---|---|---|---:|
| 0 | 0 | PC1001 / MOI | Giữ nguyên vị trí | 1001 | 0 |
| 1 | 1 | PC1002 / HUY | Lưu tạm đơn HUY | 1001 | 0 |
| 2 | 1 | PC1003 / MOI | Gán vào vị trí 1 | 1001, 1003 | 1 |
| 3 | 2 | PC1003 / MOI | Gán vào vị trí 2 | 1001, 1003, 1003 | 2 |
| 4 | 3 | PC1004 / HUY | Lưu tạm đơn HUY | 1001, 1003, 1003 | 2 |
| 5 | 3 | PC1005 / MOI | Gán vào vị trí 3 | 1001, 1003, 1003, 1005 | 3 |
| 6 | 4 | PC1005 / MOI | Gán vào vị trí 4 | 1001, 1003, 1003, 1005, 1005 | 4 |
| 7 | 5 | PC1005 / MOI | Gán vào vị trí 5 | 1001, 1003, 1003, 1005, 1005, 1005 | 5 |
| 8 | 6 | PC1006 / MOI | Gán vào vị trí 6 | 1001, 1003, 1003, 1005, 1005, 1005, 1006 | 6 |

Sau khi đọc hết 9 đơn, `W = 7`; ghi hai đơn HUY đã lưu tạm vào vị trí 7 và 8, thêm 2 phép gán. List cuối có mã: `PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004`. Hàm trả về `(7, 8)`. Chỉ duyệt vùng dữ liệu ban đầu một lần; vùng tạm chỉ giữ tham chiếu đến các đơn HUY, còn list gốc được sửa tại chỗ.

## 4. `remove` trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| Gọi `remove` cho từng đơn hủy | Mỗi lần xóa phải dịch các phần tử phía sau. Với 200.000 đơn và 100.000 đơn hủy xen kẽ, tổng số phần tử dịch có thể xấp xỉ hàng chục tỷ (cỡ `10^10`). | `O(n²)` trong trường hợp xấu |
| Dồn tại chỗ | Mỗi đơn được đọc tối đa một lần và ghi tối đa một lần; số phép dịch/ghi tuyến tính, không dịch cả đuôi sau mỗi lần xóa. | `O(n)` |

`del orders[write_index:]` ở cuối được chấp nhận vì chỉ cắt phần đuôi đúng một lần sau khi đã dồn xong. Đây là thao tác kết thúc để loại bỏ vùng thừa, không phải xóa lặp lại bên trong vòng duyệt; tổng công việc vẫn tuyến tính `O(n)`.
