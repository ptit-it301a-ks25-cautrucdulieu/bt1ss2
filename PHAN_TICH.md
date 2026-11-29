# Phân tích lỗi: tra cứu đơn hàng theo mã

- **Sinh viên thực hiện**: Đỗ Hoàng Sơn
- **Mã sinh viên**: PTIT-HCM-066
- **Môn học**: [IT301A-KS25] Cấu trúc dữ liệu & giải thuật
- **Bài tập**: Bài 1 - Lỗi tra cứu đơn hàng theo mã trên Shopee (Session 02)

---

## 1. Các giá trị của i với danh sách 4 đơn; đơn không bao giờ được xét

- Với danh sách 4 đơn (`len(orders) = 4`), điều kiện lặp ban đầu là `while i < len(orders) - 1`, tức là `while i < 3`.
- Vòng lặp sẽ duyệt qua các giá trị của `i`: `0, 1, 2`.
- Khi `i = 3`, điều kiện `3 < 3` sai, vòng lặp lập tức dừng lại.
- **Đơn không bao giờ được xét**: Đơn đứng ở vị trí cuối cùng của danh sách (vị trí chỉ số `i = 3`, mã `DH1004`).

---

## 2. Bảng chạy tay lần tra DH0903

Danh sách `week`:
1. `{"code": "DH0901", "status": "Đã giao"}`
2. `{"code": "DH0902", "status": "Đã hủy"}`
3. `{"code": "DH0903", "status": "Đang giao"}`

| Lượt | i | checked | Đơn đang xét | Ghi chú |
|---|---|---|---|---|
| 1 | 0 | 1 | `DH0901` ("Đã giao") | Mã không khớp, tăng `i` lên 1 |
| 2 | 1 | 1 | `DH0902` ("Đã hủy") | Thỏa mãn điều kiện `status == "Đã hủy"`, gọi lệnh `continue` |
| 3 | 1 | 1 | `DH0902` ("Đã hủy") | Giá trị `i` vẫn bằng 1, tiếp tục gặp `continue` |
| ... | 1 | 1 | `DH0902` ("Đã hủy") | Vòng lặp chạy vô tận |

**Vì sao vòng lặp không dừng:**
- Trong mã cũ: khi `orders[i]["status"] == "Đã hủy"`, lệnh `continue` lập tức nhảy sang lượt lặp tiếp theo mà bỏ qua câu lệnh `i += 1` ở cuối thân vòng lặp.
- Biến điều khiển `i` mãi mãi giữ nguyên giá trị bằng 1, khiến điều kiện dừng `i < len(orders) - 1` (tức `1 < 2`) luôn luôn đúng. Do đó vòng lặp rơi vào trạng thái vô tận (Infinite Loop), làm màn hình tra cứu bị treo và không phản hồi.

---

## 3. Dòng lệnh bỏ qua i += 1 và cách viết lại thân vòng lặp

- **Dòng lệnh bỏ qua `i += 1`**:
  ```python
  if orders[i]["status"] == "Đã hủy":
      continue
  ```
- **Cách viết lại thân vòng lặp**:
  Đảm bảo `i` luôn luôn được tăng lên 1 ở mọi lượt lặp, đồng thời cập nhật `checked += 1` khi đọc đơn:
  ```python
  while i < len(orders):
      checked += 1
      if orders[i]["status"] != "Đã hủy" and orders[i]["code"] == code:
          return i, checked
      i += 1
  return None, checked
  ```

---

## 4. Đơn đã hủy có được cộng vào checked không

- **Có.** Theo yêu cầu nghiệp vụ: *"mỗi đơn được đọc tính là 1, kể cả đơn bị bỏ qua. Con số này được ghi vào nhật ký để nhóm theo dõi tốc độ tra cứu"*.
- Khi duyệt qua đơn đã hủy, hệ thống vẫn phải truy xuất phần tử đó từ bộ nhớ để kiểm tra trường `status`, do đó hành động đọc đơn vẫn được tính vào số lượt xét (`checked`).

---

## 5. Tra mã DH0902 phải trả về gì

- Đơn `DH0902` có trạng thái là `"Đã hủy"`. Theo quy định nghiệp vụ: *"đơn có trạng thái 'Đã hủy' coi như không có. Tra mã của một đơn đã hủy thì trả về None"*.
- Hàm phải duyệt qua cả 3 đơn trong danh sách `week` và trả về kết quả là: `(None, 3)`.

---

## 6. Số đơn đã xét trong trường hợp tốt nhất và xấu nhất

- **Trường hợp tốt nhất (Best Case)**:
  - Đơn cần tìm nằm ngay ở vị trí đầu tiên của danh sách (`i = 0`) và có trạng thái hợp lệ.
  - Số đơn đã xét: **1 đơn** (Độ phức tạp thời gian: $O(1)$).
- **Trường hợp xấu nhất (Worst Case)**:
  - Đơn cần tìm nằm ở vị trí cuối cùng của danh sách hoặc không tồn tại trong danh sách (hoặc là đơn đã hủy).
  - Thuật toán phải duyệt qua toàn bộ $n$ đơn.
  - Số đơn đã xét: **$n$ đơn** (Độ phức tạp thời gian: $O(n)$).

---

## 7. Ba bộ dữ liệu thử

| Bộ | Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| **Mã có** | `today`, tìm `"DH1004"` | `(3, 4)` | `(3, 4)` (Đạt) |
| **Mã không có** | `today`, tìm `"DH9999"` | `(None, 4)` | `(None, 4)` (Đạt) |
| **Danh sách rỗng** | `[]`, tìm `"DH1001"` | `(None, 0)` | `(None, 0)` (Đạt) |
