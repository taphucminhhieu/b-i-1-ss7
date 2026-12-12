# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)           | Kết quả in ra khi hợp lệ                                                                                             | Thông báo trong các bẫy                                                             |
| ----------- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| 1           | không cần nhập                 | dữ liệu được in ra                                                                                                  | khi danh sách trống mà có thể không báo lỗi                                     |
| 2           | nhập tên , nhập mã , số hộp | Đã cộng thêm mã và dữ liệu đã được thêm từ phần nhập                                                    | tìm kiếm mã có sẵn trước nếu có rồi mà vẫn thêm vào làm                  |
| 3           | nhâp mã thuốc                  | Dữ liệu được in ra sẽ bao gồm vị trí tên, số lượng  sau khi được tìm đúng mã hoặc tìm đúng tên | không thấy mã thuốc : không thấy thuốc                                           |
| 4           | mã thuốc , số lượng          | Hiển thi số hộp tồn còn lại sau khi bán                                                                           | không có mã thuốc , số thuốc không hợp lệ , số hộp là số nguyên dương  |
| 5           | klhông cần nhập                | đóng chương trình                                                                                                   | không có bẫy                                                                         |

## 2. Luồng chương trình

gọi `make_shelf`() tạo danh sách ban đầu , hiển thị các chức nănng từ 1 -5 cho người dùng nhập chức năng muốn chọn, dùng match case để check lựa chọn  . Nếu chọn 1 người dùng có thể xem được danh sách quầy thuốc hiện đang mở bán . Nếu chọn 2 , Nhập thông tin tên , mã số lượng để thêm mới thuốc .Nếu chọn 3 nhập mã thuốc để tra cứu thuốc hiển thị . Nếu chọn  4 , nhập mã thuốc và số lưuọng để bán , sau khi bán xong sẽ hiện lại ds hàng tồn trong kho sau khi trừ số lượng dựa vào mã thuốc vừa nhận kia . Nếu chọn 5 cho người dùng thoát chương trình 

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | Size | Capacity | Copies tích lũy |
| ---------: | ---: | -------: | ----------------: |
|          1 |    1 |        1 |                 0 |
|          2 |    2 |        2 |                 1 |
|          3 |    3 |        4 |                 3 |
|          4 |    4 |        4 |                 3 |
|          5 |    5 |        8 |                 7 |
|          6 |    6 |        8 |                 7 |
|          7 |    7 |        8 |                 7 |
|          8 |    8 |        8 |                 7 |
|          9 |    9 |       16 |                15 |

Tổng số lần chép khi thêm n thuốc: kiểu gấp đôi capacity , tổng phần tử sẽ sao chép <2n  thành ra chi phí sao chép là o(n) 

## 4. Tìm theo mã và Big-O

| Thao tác                              | Big-O | Lý do                                                             |
| -------------------------------------- | ----- | ------------------------------------------------------------------ |
| Lấy phần tử theo vị trí`get(i)` | O(1)  | Truy cập trực tiếp bằng chỉ số                               |
| Thêm phần tử khi còn chỗ          | O(1)  | Gán vào ô trống cuối                                          |
| Thêm phần tử khi mảng đầy        | O(n)  | Tạo vùng nhớ mới và sao chép phần tử cũ                   |
| Thêm phần tử trung bình khấu hao  | O(1)  | Mảng tăng gấp đôi nên không phải sao chép thường xuyên |
| Tìm thuốc theo mã`find()`         | O(n)  | Có thể phải duyệt toàn bộ mảng                              |
| Lấy danh sách`items()`             | O(n)  | Duyệt và lấy các phần tử đang có                           |
