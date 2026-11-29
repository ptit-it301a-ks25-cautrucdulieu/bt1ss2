def find_order(orders, code):
    # Trả về (vị trí đơn trong danh sách, số đơn đã xét để tìm thấy).
    # Không tìm thấy hoặc đơn đã hủy thì trả về (None, số đơn đã xét).
    # Gặp đơn cần tìm thì dừng ngay. Bỏ qua đơn đã hủy ("Đã hủy").
    i = 0
    checked = 0
    while i < len(orders):
        checked += 1
        current_order = orders[i]
        if current_order['status'] == 'Đã hủy':
            i += 1
            continue
        
        if current_order['code'] == code:
            return i, checked
        i += 1
    return None, checked


if __name__ == "__main__":
    today = [
        {'code': 'DH1001', 'status': 'Đang giao'},
        {'code': 'DH1002', 'status': 'Đã giao'},
        {'code': 'DH1003', 'status': 'Chờ lấy hàng'},
        {'code': 'DH1004', 'status': 'Đang giao'},
    ]
    print('Tra DH1002:', find_order(today, 'DH1002'))
    print('Tra DH1004:', find_order(today, 'DH1004'))
    print('Tra DH9999:', find_order(today, 'DH9999'))
    print('Danh sách rỗng:', find_order([], 'DH1001'))

    week = [
        {'code': 'DH0901', 'status': 'Đã giao'},
        {'code': 'DH0902', 'status': 'Đã hủy'},
        {'code': 'DH0903', 'status': 'Đang giao'},
    ]
    print('Tra DH0903:', find_order(week, 'DH0903'))
    print('Tra DH0902:', find_order(week, 'DH0902'))
