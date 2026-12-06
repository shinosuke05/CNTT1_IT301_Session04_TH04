"""Nghiệp vụ tính tiền điện bậc thang cho một tổ dân phố, Điện lực EVN Hà Nội.

Mỗi hộ là một list: [mã khách hàng, tên chủ hộ, chỉ số cũ, chỉ số mới] (kWh). Điện tiêu thụ = chỉ số mới - chỉ số cũ.
Bảng giá bậc thang (minh họa, chưa gồm VAT) là list các bộ (số kWh của bậc, đơn giá đồng/kWh); bậc cuối có số kWh None (không giới hạn).
Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

TIERS = [(50, 1893), (50, 1956), (100, 2271), (100, 2860), (100, 3197), (None, 3302)]
SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    """Có sẵn. Trả về bản sao danh sách hộ mẫu."""
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    """Có sẵn. 505350 -> "505.350đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    """Có sẵn. Số kWh tiêu thụ của một hộ."""
    return customer[3] - customer[2]


def bill(kwh, tiers):
    """Tiền điện (đồng) của kwh kWh theo bảng tiers. Đệ quy trên các bậc, không vòng lặp."""
    # Cơ sở: không còn điện tiêu thụ hoặc hết bảng bậc giá
    if kwh <= 0 or not tiers:
        return 0

    tier_limit, unit_price = tiers[0]
    if tier_limit is None or kwh <= tier_limit:
        return kwh * unit_price

    # Phần còn lại tính tiếp với các bậc sau
    return tier_limit * unit_price + bill(kwh - tier_limit, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """List bộ (bậc, số kWh, tiền) cho các bậc có dùng điện, bậc 1 trước. Đệ quy, không vòng lặp."""
    # Cơ sở: hết điện tiêu thụ hoặc hết bậc giá
    if kwh <= 0 or not tiers:
        return []

    tier_limit, unit_price = tiers[0]
    used_kwh = kwh if (tier_limit is None or kwh <= tier_limit) else tier_limit
    tier_cost = used_kwh * unit_price

    return [(level, used_kwh, tier_cost)] + breakdown(kwh - used_kwh, tiers[1:], level + 1)


def total_bill(customers, tiers):
    """Tổng tiền điện của mọi hộ. Đệ quy trên list hộ, không vòng lặp."""
    # Cơ sở: danh sách hộ rỗng
    if not customers:
        return 0

    first_cost = bill(usage(customers[0]), tiers)
    return first_cost + total_bill(customers[1:], tiers)


def top_user(customers):
    """Hộ dùng nhiều kWh nhất; bằng nhau lấy hộ đứng trước; rỗng trả None. Đệ quy, không vòng lặp, không max()."""
    # Cơ sở: danh sách rỗng hoặc chỉ còn một hộ
    if not customers:
        return None
    if len(customers) == 1:
        return customers[0]

    best_of_rest = top_user(customers[1:])
    first_customer = customers[0]

    # Dùng >= để khi số kWh bằng nhau vẫn giữ hộ đứng trước
    if usage(first_customer) >= usage(best_of_rest):
        return first_customer
    return best_of_rest


def _find_customer_by_code(customers, normalized_code, index=0):
    """Tìm hộ theo mã chuẩn hóa bằng đệ quy, không sửa dữ liệu."""
    if index >= len(customers):
        return None
    if customers[index][0].strip().upper() == normalized_code:
        return customers[index]
    return _find_customer_by_code(customers, normalized_code, index + 1)


def _parse_non_negative_int(text):
    """Kiểm tra và chuyển chuỗi thành số nguyên không âm (không dùng int() bừa bãi cho chuỗi có dấu +/-)."""
    if not isinstance(text, str):
        raise ValueError("Chỉ số phải là số nguyên không âm")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Chỉ số phải là số nguyên không âm")
    digits = "0123456789"
    for ch in cleaned:
        if ch not in digits:
            raise ValueError("Chỉ số phải là số nguyên không âm")
    return int(cleaned)


def update_reading(customers, code, reading_text):
    """Ghi chỉ số mới cho hộ có mã code, trả về hộ đó. Lỗi (dữ liệu giữ nguyên): "Không có khách hàng <MÃ>",
    "Chỉ số phải là số nguyên không âm", "Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)"."""
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    target = _find_customer_by_code(customers, normalized_code)
    if target is None:
        raise ValueError(f"Không có khách hàng {normalized_code}")

    new_reading = _parse_non_negative_int(reading_text)
    old_reading = target[2]
    if new_reading < old_reading:
        raise ValueError(f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({old_reading})")

    target[3] = new_reading
    return target