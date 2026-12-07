# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 |Không có | Danh sách đơn giao và thông tin cần thiết|Không có |
| 2 |Mã đơn<str>,tên người nhận<str>,quận<str>,số tiền thu hộ<number> |In thông báo "Đã thêm đơn <mã>.Hiện có <n>" |`add_order` báo `ValueError` với đúng thông báo trong docstring (mã trống, mã đã tồn tại, người nhận trống, quận trống, tiền thu hộ không phải số nguyên không âm); `main.py` in `Lỗi: <thông báo>`, danh sách giữ nguyên.|
| 3 |Mã đơn <str> |in đơn tìm thấy hoặc `Không tìm thấy đơn <mã>`|Mã tra cứu gõ không chuẩn hoặc mã không có in Không tìm thấy đơn <mã> (đã so sánh <n> mã).|
| 4 |Quận <str> |In `Quận <tên> có <k> đơn` |ko phân biệt hoa thường,nếu ko có đơn quận đó thì in Quận <tên> có 0 đơn |
| Menu |Số (number) |Thực hiện chức năng tương ứng |Nhập abc, 7, 2.5 hoặc bấm Enter trống: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5" |

## 2. Luồng chương trình
Khởi tạo dữ liệu và bắt đầu vòng lặp -> Nhập và kiểm tra lựa chọn menu -> Xử lý chức năng
- Chọn 1: xem danh sách đơn và tổng tiền thu hộ
- CHọn 2: Yêu cầu người dùng nhập mã, người nhận, quận, tiền thu hộ,thỏa mãn các điều kiện thì thêm mới thành công
- Chọn 3:Yêu cầu nhập mã đơn cần tra cứu,in thông tin mã nếu tìm thấy hoặc thông báo không tìm thấy
- Chọn 4:Yêu cầu nhập tên quận cần tra cứu,sau đó in kết quả tìm thấy hoặc không tìm thấy kèm số lần so sánh
- Chọn 5: in "Đã lưu ca làm việc. Tạm biệt!" và thoát vòng lặp
## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu |1 |1 |
| Mã ở cuối | 5|n |
| Mã không có |5 |n |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
|1 |O(n) |Mỗi lần hiển thị cần duyệt toàn bộ danh sách |
|2 |O(n) |Mỗi lần thêm cần kiểm tra xem mã đơn đó trùng hay chưa để thêm mới |
|3 |O(n) |Mỗi lần tra cứu cần duyệt qua toàn bộ mảng để kiểm tra xem mã có mã tồn tại trong mảng hay ko |
|4 |O(n) |Mỗi lần kiểm tra cần duyệt từ đầu đến cuối rồi cộng dồn vào biến đếm sau đó hiển thị |

