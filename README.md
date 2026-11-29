# BÁO CÁO PHÂN TÍCH LỖI VÀ KHẮC PHỤC HỆ THỐNG TRA CỨU ĐƠN HÀNG SHOPEE

> 👤 **Học viên:** Đỗ Hoàng Sơn | **Mã SV:** PTIT-HCM-066
> 🏫 **Môn học:** ptit-it301a-ks25-cautrucdulieu

---

## 📊 Sơ đồ thiết kế hệ thống (Flowchart)

> 💡 *Sơ đồ dưới đây được render tự động trực tiếp trên GitHub bằng Mermaid. Bạn cũng có thể tải file **`bt1.drawio`** trong repository này để mở và chỉnh sửa trực tiếp trên [Draw.io (diagrams.net)](https://app.diagrams.net).* 

```mermaid
graph TD
  Start([Bắt đầu]) --> Init[Khởi tạo i = 0, checked = 0]
  Init --> CheckLoop{i < len orders?}
  CheckLoop -- Sai --> ReturnNone[Trả về None, checked]
  CheckLoop -- Đúng --> CheckCancel{orders i status == Đã hủy?}
  CheckCancel -- Đúng --> IncOnly[i += 1 - Bỏ qua đơn hủy]
  IncOnly --> CheckLoop
  CheckCancel -- Sai --> IncChecked[checked += 1]
  IncChecked --> CheckCode{orders i code == code?}
  CheckCode -- Đúng --> ReturnFound[Trả về i, checked]
  CheckCode -- Sai --> IncBoth[i += 1]
  IncBoth --> CheckLoop
  ReturnNone --> End([Kết thúc])
  ReturnFound --> End
```

---

## Nhiệm vụ 1: Phân tích lỗi (PHAN_TICH.md)

Dưới đây là phần phân tích chi tiết các lỗi logic phát sinh trong hàm 'find_order' của hệ thống tra cứu đơn hàng phiên bản cũ (Legacy Code).

- Với danh sách 4 đơn hôm nay, điều kiện vòng lặp 'i < len(orders) - 1' khiến biến 'i' chỉ chạy các giá trị từ 0 đến 2 (với len = 4 thì len - 1 = 3). Do đó, đơn đứng ở vị trí cuối cùng (vị trí 3, tương ứng với 'DH1004') tuyệt đối không bao giờ được xét đến.
- Bảng chạy tay lần tra 'DH0903' trên danh sách tuần trước (week = ['DH0901': Đã giao, 'DH0902': Đã hủy, 'DH0903': Đang giao]): Ở lượt xét phần tử thứ 2 (index i = 1, mã 'DH0902', trạng thái 'Đã hủy'), lệnh 'continue' được kích hoạt, dẫn đến việc lệnh 'i += 1' phía dưới bị bỏ qua hoàn toàn. Từ lượt này trở đi, 'i' bị kẹt cứng ở giá trị 1 mãi mãi, tạo ra vòng lặp vô hạn (infinite loop) làm chương trình đứng yên.
- Quy tắc nghiệp vụ yêu cầu số đơn đã xét phải tính cả đơn đã hủy. Trong mã hiện tại, 'checked += 1' lại đặt bên dưới câu lệnh kiểm tra trạng thái hủy, khiến đơn đã hủy không được cộng vào bộ đếm.
- Tra mã 'DH0902' (đơn đã hủy) phải trả về 'None' theo đúng quy định nghiệp vụ 'Đơn đã hủy coi như không có'.
- Số đơn đã xét: Trường hợp tốt nhất là 1 đơn (mã cần tìm nằm ở đầu danh sách chưa bị hủy). Trường hợp xấu nhất là n đơn (mã cần tìm nằm ở cuối danh sách hoặc không tồn tại trong danh sách). Trường hợp xấu nhất xảy ra khi khách tra một mã không có hoặc mã nằm ở phần tử cuối cùng.
- Ba bộ dữ liệu kiểm thử (Test Cases) để đảm bảo hàm đúng và dừng: (1) Mã có: today với 'DH1004', kết quả mong đợi (3, 4); (2) Mã không có: today với 'DH9999', kết quả mong đợi (None, 4); (3) Danh sách rỗng: [], kết quả mong đợi (None, 0).

## Nhiệm vụ 2: Sửa lỗi trong tra_cuu.py

Đã tiến hành sửa lại hàm 'find_order' để khắc phục triệt để các lỗi về điều kiện dừng vòng lặp, xử lý đơn hủy, cập nhật biến đếm 'checked' và trả về 'None' đúng chuẩn khi không tìm thấy đơn.

| Trường hợp tra cứu | Đầu vào | Kết quả thực tế mong đợi | Trạng thái kiểm tra |
| --- | --- | --- | --- |
| Tra DH1002 | today, 'DH1002' | (1, 2) | Đạt |
| Tra DH1004 | today, 'DH1004' | (3, 4) | Đạt |
| Tra DH9999 | today, 'DH9999' | (None, 4) | Đạt |
| Danh sách rỗng | [], 'DH1001' | (None, 0) | Đạt |
| Tra DH0903 | week, 'DH0903' | (2, 3) | Đạt |
| Tra DH0902 | week, 'DH0902' | (None, 3) | Đạt |

---

## 📁 Danh sách tệp tin nộp bài trong Repository
- 📝 `bt1.docx`: Báo cáo tài liệu phân tích nghiệp vụ hoàn chỉnh.
- 🎨 `bt1.drawio`: File thiết kế sơ đồ chuẩn theo quy định đề bài (mở trực tiếp bằng [Draw.io](https://app.diagrams.net) hoặc Lucidchart).
- 💻 `tra_cuu.py`: Mã nguồn chương trình.
