# Bài Tập 1 - Session 2: Lỗi tra cứu đơn hàng theo mã trên Shopee

- **Học viên**: Đỗ Hoàng Sơn
- **Mã sinh viên**: PTIT-HCM-066
- **Lớp**: [IT301A-KS25] Cấu trúc dữ liệu & giải thuật
- **Repository**: [bt1ss2](https://github.com/ptit-it301a-ks25-cautrucdulieu/bt1ss2)

---

## 1. Bối cảnh & Đề bài

![Lỗi tra cứu đơn hàng theo mã trên Shopee](minh_hoa.png)

Hàm `find_order(orders, code)` thực hiện tìm kiếm tuần tự đơn hàng của khách hàng theo mã đơn:
- **Vị trí**: Trả về vị trí của đơn (tính từ 0), hoặc `None` nếu không tìm thấy.
- **Số đơn đã xét**: Mỗi đơn được đọc tính là 1, kể cả đơn bị bỏ qua.
- **Quy tắc nghiệp vụ**: Đơn có trạng thái **"Đã hủy"** coi như không có. Tra mã của một đơn đã hủy thì trả về `None`.

---

## 2. Kết quả kiểm tra (Unit Test)

Chạy kiểm tra tự động với tệp `kiem_tra.py`:
```bash
python3 kiem_tra.py
```

Kết quả:
```text
ĐẠT      | tìm đơn đầu và đơn ở giữa
ĐẠT      | tìm đơn đứng cuối danh sách
ĐẠT      | không tìm thấy và danh sách rỗng trả về None
ĐẠT      | bỏ qua đơn đã hủy và luôn dừng
ĐẠT      | số đơn đã xét trong trường hợp xấu nhất
Kết quả: 5/5 mục đạt
```

---

## 3. Cấu trúc thư mục bài làm
- `tra_cuu.py`: Mã nguồn hoàn chỉnh đã sửa các lỗi vòng lặp và xử lý đúng logic nghiệp vụ.
- `kiem_tra.py`: Kịch bản kiểm tra tự động 5 tiêu chí của bài.
- `PHAN_TICH.md`: Tài liệu phân tích chuyên sâu các lỗi thuật toán và trường hợp kiểm thử.
- `bt1.docx`: Báo cáo chi tiết định dạng Word (.docx) nộp bài.
- `minh_hoa.png`: Sơ đồ hình ảnh minh họa bài toán.
