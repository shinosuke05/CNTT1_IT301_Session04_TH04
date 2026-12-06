# Phân tích và thiết kế: tiền điện bậc thang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem tiền điện (1 - Tất cả) | Lựa chọn menu phụ '1' (str) | Mỗi hộ 1 dòng: <mã> \| <tên> \| <kWh> kWh \| <tiền> | Không có hộ nào dùng điện thì vẫn in 0 kWh \| 0đ. |
| 1. Xem tiền điện (2 - Chi tiết bậc) | Lựa chọn '2', mã KH (str, không phân biệt hoa/thường, có thể thừa khoảng trắng) | Các dòng Bậc <i>: <kWh> kWh = <tiền> | Bẫy 2 (0 kWh): Tháng này không dùng điện..<br>Bẫy 3 (mã sai): Lỗi: Không có khách hàng <MÃ>. |
| 2. Ghi chỉ số mới | Mã KH (str), chỉ số mới (str) | Đã ghi <mã>: <kWh> kWh, <tiền>. | Bẫy 3: Lỗi: Không có khách hàng <MÃ>, Lỗi: Chỉ số phải là số nguyên không âm, Lỗi: Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>) (dữ liệu giữ nguyên). |
| 3. Tổng tiền cả tổ | Lựa chọn '3' (str) | Tổng tiền điện cả tổ: <tiền> | Danh sách rỗng trả về 0đ. |
| 4. Hộ dùng nhiều điện nhất | Lựa chọn '4' (str) | Dùng nhiều nhất: <mã> - <tên> (<kWh> kWh) | Danh sách rỗng: Chưa có dữ liệu hộ dân.. Bằng kWh lấy hộ đứng trước. |
| 5. Thoát | Lựa chọn '5' (str) | Đã chốt sổ ghi điện. Tạm biệt! | Bẫy 4 (menu chính sai): Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.; menu phụ sai: Lựa chọn không hợp lệ.. |

## 2. Luồng chương trình
- Khởi tạo danh sách hộ dân bằng make_customers() và giữ nguyên bảng giá TIERS.
- main() in menu chính (1–5), đọc lựa chọn người dùng (đã .strip()):
  - '1': gọi view_menu(customers) -> hỏi cách xem '1' hoặc '2'. Nếu '1', đệ quy in từng hộ với usage(c) và bill(usage(c), TIERS). Nếu '2', nhập mã KH (chuẩn hóa .strip().upper()), tìm hộ; nếu không thấy in Lỗi: Không có khách hàng <MÃ>; nếu usage == 0 in Tháng này không dùng điện.; ngược lại đệ quy in từng phần tử của breakdown(usage, TIERS). Nếu lựa chọn phụ khác '1' và '2', in Lựa chọn không hợp lệ..
  - '2': nhập mã KH và chuỗi chỉ số mới, gọi update_reading(customers, code, reading_text); nếu thành công in Đã ghi <mã>: <kWh> kWh, <tiền>., nếu bắt ValueError in Lỗi: <message>.
  - '3': tính tổng bằng total_bill(customers, TIERS) và in Tổng tiền điện cả tổ: <money(tong)>.
  - '4': tìm hộ cao nhất bằng top_user(customers) và in Dùng nhiều nhất: <mã> - <tên> (<kWh> kWh).
  - '5': in Đã chốt sổ ghi điện. Tạm biệt! và kết thúc chương trình.
  - Khác '1'–'5': in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và lặp lại menu chính.
## 3. Bốn hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| bill | kwh <= 0 hoặc tiers rỗng -> trả về 0. | Lấy bậc đầu (limit, price) = tiers[0]. Nếu limit is None hoặc kwh <= limit, tính kwh  price cộng bill(0, tiers[1:]); ngược lại tính limit  price + bill(kwh - limit, tiers[1:]). | Mỗi lần gọi hoặc giảm kwh hoặc cắt bỏ bậc đầu (tiers[1:]), nên kwh chạm <= 0 hoặc tiers hết phần tử. |
| breakdown | kwh <= 0 hoặc tiers rỗng -> trả về []. | Lấy bậc đầu (limit, price) = tiers[0]. Xác định used = kwh nếu limit is None hoặc kwh <= limit, else limit. Ghép [(level, used, used  price)] + breakdown(kwh - used, tiers[1:], level + 1). | kwh giảm dần về 0 và tiers thu ngắn mỗi bước nên chắc chắn chạm cơ sở. |
| total_bill | customers rỗng -> trả về 0. | Tính tiền hộ đầu bill(usage(customers[0]), tiers) cộng với total_bill(customers[1:], tiers). | Độ dài danh sách customers[1:] giảm 1 sau mỗi lời gọi và tiến về 0. |
| top_user | customers rỗng -> trả về None; còn 1 hộ -> trả về customers[0]. | Gọi best_rest = top_user(customers[1:]). So sánh usage(customers[0]) với usage(best_rest) bằng >= để khi bằng nhau giữ hộ đứng trước (customers[0]). | Mỗi bước cắt bớt 1 phần tử (customers[1:]), số hộ giảm dần về 1 hoặc 0. |

Chạy tay bill(230, TIERS):

| Tầng | kWh còn lại | Bậc | kWh tính ở bậc | Tiền bậc |
|---|---|---|---|---|
| 1 | 230 | Bậc 1 (50, 1893) | 50 | 50  1893 = 94.650 |
| 2 | 180 | Bậc 2 (50, 1956) | 50 | 50  1956 = 97.800 |
| 3 | 130 | Bậc 3 (100, 2271) | 100 | 100  2271 = 227.100 |
| 4 | 30 | Bậc 4 (100, 2860) | 30 | 30  2860 = 85.800 |
| 5 (cơ sở) | 0 | — | 0 | 0 (tổng quay lên: 505.350đ) |

## 4. Độ sâu đệ quy
- bill(kwh, tiers): Phụ thuộc vào số bậc đã duyệt (tối đa len(tiers) tầng, ở đây là 6 bậc), không phụ thuộc trực tiếp vào độ lớn của kwh (ví dụ 100.000 kWh cũng chỉ đi qua tối đa 6 bậc).
- total_bill(customers, tiers) (và top_user(customers)): Phụ thuộc vào số hộ trong danh sách (len(customers)), độ sâu call stack tối đa bằng len(customers) + 1.
- Nếu tổ có 2.000 hộ: bill vẫn chỉ có độ sâu tối đa 6 (rất nhỏ), nhưng total_bill và top_user đệ quy tuyến tính qua từng hộ sẽ có độ sâu call stack khoảng 2.001 khung gọi (gần/vượt giới hạn đệ quy mặc định của CPython là 1000 nếu không tăng sys.setrecursionlimit hoặc chia để trị theo từng nửa danh sách).