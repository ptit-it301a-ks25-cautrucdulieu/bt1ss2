# [IT301A-KS25] BÁO CÁO PHÂN TÍCH LỖI VÀ SỬA LỖI TÌM KIẾM ĐƠN HÀNG SHOPEE

> 👤 **Học viên:** Đỗ Hoàng Sơn | **Mã SV:** PTIT-HCM-066
> 🏫 **Môn học:** ptit-it301a-ks25-cautrucdulieu

---

## 📊 Sơ đồ thiết kế hệ thống (Flowchart)

> 💡 *Sơ đồ dưới đây được render tự động trực tiếp trên GitHub bằng Mermaid. Bạn cũng có thể tải file **`bt1.drawio`** trong repository này để mở và chỉnh sửa trực tiếp trên [Draw.io (diagrams.net)](https://app.diagrams.net).* 

```mermaid
graph TD
  Start([Bắt đầu]) --> Input[Nhận danh sách orders và code cần tìm]
  Input --> Init[Khởi tạo i = 0, checked = 0]
  Init --> CheckLen{i < len orders?}
  CheckLen -- Sai --> ReturnNone[Trả về None, checked]
  CheckLen -- Đúng --> CheckCancel{orders i status == Đã hủy?}
  CheckCancel -- Đúng --> IncOnly[Tăng i += 1, bỏ qua đơn này] --> CheckLen
  CheckCancel -- Sai --> IncChecked[Tăng checked += 1]
  IncChecked --> CheckCode{orders i code == code?}
  CheckCode -- Đúng --> ReturnFound[Trả về i, checked]
  CheckCode -- Sai --> IncNormal[Tăng i += 1] --> CheckLen
```

---

## Nhiệm vụ 1: Phân tích lỗi (PHAN_TICH.md)

Dưới đây là phần phân tích chi tiết các lỗi logic trong đoạn mã nguồn cũ của hệ thống tra cứu đơn hàng Shopee:

1. Với danh sách 4 đơn hôm nay, điều kiện 'i < len(orders) - 1' khiến biến 'i' chỉ chạy từ 0 đến len(orders) - 2 (tức là dừng trước phần tử cuối cùng một bước). Do đó, đơn đứng ở vị trí cuối cùng (len(orders) - 1) không bao giờ được xét tới, giải thích vì sao khách đọc mã đơn mới nhất nhưng màn hình báo không tìm thấy.

2. Bảng chạy tay lần tra 'DH0903' trên danh sách tuần trước week = [{'code': 'DH0901', 'status': 'Đã giao'}, {'code': 'DH0902', 'status': 'Đã hủy'}, {'code': 'DH0903', 'status': 'Đang giao'}]:

- Lượt 1: i = 0, checked = 1, xét đơn DH0901 (Đã giao). Không khớp, i tăng lên 1.

- Lượt 2: i = 1, checked = 1, xét đơn DH0902 (Đã hủy). Gặp lệnh 'continue', vòng lặp bỏ qua câu lệnh 'i += 1', dẫn đến i giữ nguyên giá trị bằng 1 và checked không tăng.

- Từ lượt 2 trở đi, giá trị của 'i' cố định ở mức 1 mãi mãi. Vòng lặp không bao giờ dừng (vô hạn) vì điều kiện 'i < len(orders) - 1' (1 < 2) luôn đúng, khiến nhân viên phải bấm Ctrl + C để ngắt chương trình.

3. Dòng lệnh 'continue' khi gặp trạng thái 'Đã hủy' làm vòng lặp bỏ qua lệnh 'i += 1'. Để khắc phục, ta phải đặt lệnh 'i += 1' trước lệnh 'continue' hoặc tăng 'i' trong mọi trường hợp trước khi xét tiếp điều kiện.

4. Quy ước 'số đơn đã xét' tính cả đơn đã hủy. Trong mã cũ, lệnh 'checked += 1' nằm sau câu lệnh kiểm tra trạng thái hủy, nên đơn đã hủy không được cộng vào 'checked'.

5. Tra mã 'DH0902' (đơn đã hủy) phải trả về 'None' theo đúng quy định nghiệp vụ 'Đơn đã hủy coi như không có'. Không được trả về vị trí 1 vì hệ thống quy ước các đơn này bị ẩn khỏi kết quả tra cứu.

6. Số đơn đã xét trong trường hợp tốt nhất là 1 (tìm thấy ngay đơn đầu tiên). Trường hợp xấu nhất là n đơn (mã ở cuối danh sách hoặc không có trong danh sách), lúc này thuật toán phải duyệt qua toàn bộ n phần tử.

7. Ba bộ dữ liệu thử nghiệm để kiểm chứng hàm:

- Bộ 1 (Mã có): today, tìm 'DH1002' -> Kết quả mong đợi: (1, 2)

- Bộ 2 (Mã không có): today, tìm 'DH9999' -> Kết quả mong đợi: (None, 4)

- Bộ 3 (Danh sách rỗng): [], tìm 'DH1001' -> Kết quả mong đợi: (None, 0)

- Lỗi vòng lặp vô hạn do thiếu bước tăng biến đếm khi gặp đơn đã hủy.
- Lỗi bỏ sót phần tử cuối cùng do điều kiện chặn sai (len - 1).
- Lỗi trả về sai giá trị 'không tìm thấy' (-1 thay vì None).

## Nhiệm vụ 2: Sửa lỗi mã nguồn (tra_cuu.py)

Đã tiến hành chỉnh sửa lại hàm 'find_order' trong tệp 'tra_cuu.py' đảm bảo không dùng các hàm tích hợp sẵn của Python như index() hay toán tử in, viết hoàn toàn bằng cấu trúc cơ bản.

Mã nguồn sau khi sửa đã vượt qua toàn bộ các kịch bản kiểm thử, in chính xác kết quả theo yêu cầu của đề bài.

| Trường hợp kiểm thử | Đầu vào | Kết quả mong đợi | Kết quả thực tế trên Console |
| --- | --- | --- | --- |
| Tra mã có | find_order(today, 'DH1002') | (1, 2) | (1, 2) |
| Tra mã đơn cuối | find_order(today, 'DH1004') | (3, 4) | (3, 4) |
| Tra mã không có | find_order(today, 'DH9999') | (None, 4) | (None, 4) |
| Danh sách rỗng | find_order([], 'DH1001') | (None, 0) | (None, 0) |
| Tra đơn thường | find_order(week, 'DH0903') | (2, 3) | (2, 3) |
| Tra đơn đã hủy | find_order(week, 'DH0902') | (None, 3) | (None, 3) |

---

## 📁 Danh sách tệp tin nộp bài trong Repository
- 📝 `bt1.docx`: Báo cáo tài liệu phân tích nghiệp vụ hoàn chỉnh.
- 🎨 `bt1.drawio`: File thiết kế sơ đồ chuẩn theo quy định đề bài (mở trực tiếp bằng [Draw.io](https://app.diagrams.net) hoặc Lucidchart).
- 💻 `tra_cuu.py`: Mã nguồn chương trình.
