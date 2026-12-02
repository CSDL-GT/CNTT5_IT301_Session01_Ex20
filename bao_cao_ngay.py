"""Báo cáo cuối ngày cho một ngành hàng trên Shopee."""


def daily_report(orders):
    """Có sẵn: bản đang chạy. orders là list dict {"code", "buyer", "amount"}. Không sửa hàm này."""
    total = 0
    for o in orders:
        total += o["amount"]

    buyers = []
    for o in orders:
        if o["buyer"] not in buyers:
            buyers.append(o["buyer"])

    best_buyer, best_spent = None, -1
    for b in buyers:
        spent = 0
        for o in orders:
            if o["buyer"] == b:
                spent += o["amount"]
        if spent > best_spent:
            best_buyer, best_spent = b, spent

    big = []
    for o in orders:
        average = sum(x["amount"] for x in orders) / len(orders)
        if o["amount"] > 2 * average:
            big.append(o["code"])

    orders.sort(key=lambda o: o["amount"], reverse=True)
    return {"total": total, "buyers": len(buyers), "best_buyer": best_buyer,
            "big_orders": big, "largest": orders[0]["code"]}


def daily_report_fast(orders):
    """Bản tối ưu O(n log n): không sửa orders, không dùng set/dict/collections để gom khách."""
    n = len(orders)
    # Bẫy 4: Ngày không có đơn
    if n == 0:
        return {
            "total": 0,
            "buyers": 0,
            "best_buyer": None,
            "big_orders": [],
            "largest": None,
        }

    total = 0
    max_amount = -1
    largest_code = None
    # Lưu (tên_khách, chỉ_số_xuất_hiện_gốc, số_tiền) để gom nhóm bằng sắp xếp
    buyer_records = []

    for idx, o in enumerate(orders):
        amt = o["amount"]
        total += amt

        # Bẫy 2: Dùng '>' nghiêm ngặt để giữ đơn đứng trước nếu bằng giá trị cao nhất
        if amt > max_amount:
            max_amount = amt
            largest_code = o["code"]

        buyer_records.append((o["buyer"], idx, amt))

    # Tính trung bình 1 lần duy nhất -> O(n) thay vì O(n^2)
    threshold = 2 * (total / n)
    big_orders = [o["code"] for o in orders if o["amount"] > threshold]

    # Sắp xếp tuple (buyer, idx, amount) -> O(n log n)
    # Các đơn của cùng một buyer nằm liền nhau, và đơn đầu tiên của cụm có idx nhỏ nhất
    buyer_records.sort()

    buyers_count = 0
    best_buyer = None
    best_spent = -1
    best_first_idx = n

    curr_buyer = buyer_records[0][0]
    curr_first_idx = buyer_records[0][1]
    curr_spent = 0

    for buyer, idx, amt in buyer_records:
        if buyer == curr_buyer:
            curr_spent += amt
        else:
            buyers_count += 1
            # Bẫy 1: Nếu bằng tiền chi tiêu, chọn khách có chỉ số xuất hiện đầu tiên nhỏ hơn
            if curr_spent > best_spent or (
                curr_spent == best_spent and curr_first_idx < best_first_idx
            ):
                best_spent = curr_spent
                best_buyer = curr_buyer
                best_first_idx = curr_first_idx

            curr_buyer = buyer
            curr_first_idx = idx
            curr_spent = amt

    # Xử lý cụm khách hàng cuối cùng sau vòng lặp
    buyers_count += 1
    if curr_spent > best_spent or (
        curr_spent == best_spent and curr_first_idx < best_first_idx
    ):
        best_spent = curr_spent
        best_buyer = curr_buyer
        best_first_idx = curr_first_idx

    return {
        "total": total,
        "buyers": buyers_count,
        "best_buyer": best_buyer,
        "big_orders": big_orders,
        "largest": largest_code,
    }


if __name__ == "__main__":
    sample_orders = [
        {"code": "DH01", "buyer": "an", "amount": 500000},
        {"code": "DH02", "buyer": "binh", "amount": 1200000},
        {"code": "DH03", "buyer": "chi", "amount": 300000},
        {"code": "DH04", "buyer": "binh", "amount": 400000},
        {"code": "DH05", "buyer": "an", "amount": 100000},
        {"code": "DH06", "buyer": "dung", "amount": 1600000},
        {"code": "DH07", "buyer": "chi", "amount": 0},
    ]

    # Tạo bản sao cho hàm cũ vì hàm cũ làm biến đổi list đầu vào
    orders_for_old = [dict(o) for o in sample_orders]
    print("Bản đang chạy:", daily_report(orders_for_old))
    print("Thứ tự đơn sau khi chạy:", [o["code"] for o in orders_for_old])

    print("Bản của bạn:  ", daily_report_fast(sample_orders))
    print("Thứ tự đơn sau khi chạy:", [o["code"] for o in sample_orders])
    print("Ngày chưa có đơn:", daily_report_fast([]))