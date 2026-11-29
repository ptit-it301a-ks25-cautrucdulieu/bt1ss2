"""Tra cứu đơn hàng theo mã trên Shopee.

Sinh viên thực hiện: Đỗ Hoàng Sơn
Mã sinh viên: PTIT-HCM-066
Lớp: IT301A-KS25 - Cấu trúc dữ liệu & Giải thuật
"""


def find_order(orders, code):
    """Tìm kiếm tuần tự đơn hàng theo mã code.
    Trả về bộ hai giá trị (vị trí đơn tìm thấy, số đơn đã xét).
    Đơn có trạng thái 'Đã hủy' coi như không có -> trả về None.
    Nếu không tìm thấy hoặc danh sách rỗng -> trả về (None, số đơn đã xét).
    """
    i = 0
    checked = 0
    n = len(orders)
    
    while i < n:
        checked += 1
        # Đơn hợp lệ và khớp mã tìm kiếm
        if orders[i]["status"] != "Đã hủy" and orders[i]["code"] == code:
            return i, checked
        i += 1
        
    return None, checked


if __name__ == "__main__":
    today = [
        {"code": "DH1001", "status": "Đang giao"},
        {"code": "DH1002", "status": "Đã giao"},
        {"code": "DH1003", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "status": "Đang giao"},
    ]
    print("Tra DH1002:", find_order(today, "DH1002"))
    print("Tra DH1004:", find_order(today, "DH1004"))
    print("Tra DH9999:", find_order(today, "DH9999"))
    print("Danh sách rỗng:", find_order([], "DH1001"))

    week = [
        {"code": "DH0901", "status": "Đã giao"},
        {"code": "DH0902", "status": "Đã hủy"},
        {"code": "DH0903", "status": "Đang giao"},
    ]
    print("Tra DH0903:", find_order(week, "DH0903"))
    print("Tra DH0902:", find_order(week, "DH0902"))
