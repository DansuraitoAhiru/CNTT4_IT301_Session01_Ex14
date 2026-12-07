# Phân tích và thiết kế: bảng xếp hạng sản phẩm bán chạy

## 1. Input / Output
| **Hàm** | **Đầu vào (kiểu dữ liệu)** | **Trả về khi hợp lệ** | **Trả về trong các bẫy** |
| --- | --- | --- | --- |
| `top_k_v1(sales, k)` | ales, code, sold; k: int | List tuple (code, sold), tối đa k sản phẩm, sold giảm dần | k <= 0 hoặc sales rỗng: []; k > len(sales): trả về toàn bộ sản phẩm |
| `top_k_v2(sales, k)` | Giống top_k_v1 | Giống top_k_v1 | Giống top_k_v1 |
| `top_message(sales, k)` | sales, k | Chuỗi thông báo top sản phẩm, số lượng đc xếp hàng thự tế | k <= 0: "Số sản phẩm cần xếp hạng phải lớn hơn 0."; sales rỗng: "Gian hàng chưa bán được sản phẩm nào."; nếu k > len(sales), thông báo dùng số sản phẩm thực tế |

## 2. Giải pháp 1

Ý tường:
Dùng sorted() để tạo một danh sách mới được sắp xếp theo số lượng bán giảm dần. Gán biến mới sau đó lấy k phần tử đầu tiên ra. Chuyển mỗi sản phẩm thành tuple (code, sold) rồi return kết quả.

Minh họa trên ví dụ ở mục 1:
Dữ liệu ban đầu: SP01(95), SP02(40), SP03(120), SP04(7), SP05(95), SP06(60)
Sau khi sắp xếp: SP03(120), SP01(95), SP05(95), SP06(60), SP02(40), SP04(7)
Với k = 3, kết quả:
[('SP03', 120), ('SP01', 95), ('SP05', 95)]

Mã giả:
Hàm top_k_v1(sales, k):
    Nếu k <= 0 hoặc sales rỗng:
        Trả về []

    Tạo danh sách mới bằng cách sắp xếp sales theo sold giảm dần
    Lấy k phần tử đầu tiên
    Chuyển mỗi sản phẩm thành tuple (code, sold)
    Trả về danh sách kết quả

## 3. Giải pháp 2

Ý tưởng:
Duyệt lần lượt từng sản phẩm và chèn sản phẩm đó vào đúng vị trí trong danh sách top k đang được duy trì. Dùng tìm kiếm nhị phân để tìm vị trí chèn; sản phẩm bán có sold nhiều hơn thì đứng trước, bán bằng nhau thì sản phẩm xuất hiện trước được đứng trước. Nếu danh sách vượt quá k phần tử thì loại bỏ phần tử cuối, nếu chỉ lấy top 3, chèn đứa nào nhỏ hơn loại, lớn hơn đứa cuối thì ok chèn, xóa đứa cuối.

Minh họa trên ví dụ ở mục 1:
- Xét SP01(95): Chưa có sản phẩm nào nên đưa SP01 vào ds [SP01(95)]
- Xét SP02(40): SP02 bán được 40, ít hơn SP01 nên đứng phía sau [SP01(95), SP02(40)]
- Xét SP03(120): [SP03(120), SP01(95), SP02(40)]
- Xét SP04(7): SP04 chỉ bán được 7, thấp hơn cả 3 sản phẩm đang có. Nếu đưa vào cuối thì danh sách có 4 sp, vượt quá top 3 nên loại SP04; danh sách vẫn là [SP03(120), SP01(95), SP02(40)]
- Xét SP05(95): chèn sau SP01(95); loại phần tử cuối [SP03(120), SP01(95), SP05(95)]
- Xét SP06(60): chèn vào sau hai sản phẩm có số lượng bán cao hơn; loại phần tử cuối giữ nguyên [SP03(120), SP01(95), SP05(95)]

Mã giả:
Hàm top_k_v2(sales, k):
    Nếu k <= 0 hoặc sales rỗng:
        Trả về []

    Tạo danh sách top_sales rỗng

    Với mỗi sản phẩm trong sales:
        Dùng tìm kiếm nhị phân tìm vị trí chèn
        Chèn (code, sold) vào vị trí đó

        Nếu số phần tử trong top_sales > k:
            Xóa phần tử cuối

    Trả về top_sales

## 4. Đo thời gian bằng timeit

| **n** | **k** | **Giải pháp 1 (giây)** | **Giải pháp 2 (giây)** |
| ---: | ---: | ---: | ---: |
| 200.000 | 3 | Điền kết quả chạy thực tế | Điền kết quả chạy thực tế |
| 200.000 | 100 | Điền kết quả chạy thực tế | Điền kết quả chạy thực tế |
| 200.000 | 2.000 | Điền kết quả chạy thực tế | Điền kết quả chạy thực tế |

**Phiên bản Python và máy đo:** Điền sau khi chạy thử trên máy của bạn.

## 5. So sánh

| **Tiêu chí** | **Giải pháp 1** | **Giải pháp 2** |
| --- | --- | --- |
| Thời gian (Big-O) | O(n log n) | O(n^2) |
| Bộ nhớ phụ (Big-O) | O(n)  | O(n) |
| Kết quả đo | Điền số đo thực tế` | Điền số đo thực tế |
| Dễ đọc, dễ bảo trì | Dễ đọc, ngắn, gần gũi hơn, tận dụng hàm có sẵn của Python | Nhiều bước, nhiều logic hơn, cần xử lý đúng vị trí chèn và thứ tự khi bằng nhau nữa, xong xác định độ khó cũng lú |
| Phù hợp với bối cảnh | Phù hợp khi cần xem toàn bộ bảng xếp hạng hoặc k quá lớn | Phù hợp khi thường chỉ xem top nhỏ như 3 5 10 và muốn tiết kiệm bộ nhớ |

**Giải pháp được chọn và lý do:**

## 6. Chạy tay

Với k = 3, trạng thái danh sách sau khi xét từng sản phẩm:
| **Sản phẩm được xét** | **Giải pháp 1** | **Giải pháp 2** |
| --- | --- | --- |
| SP01 (95) | Chưa sắp xếp: `[SP01(95)]` | `[SP01(95)]` |
| SP02 (40) | Chưa sắp xếp: `[SP01(95), SP02(40)]` | `[SP01(95), SP02(40)]` |
| SP03 (120) | Top 3: `[SP03(120), SP01(95), SP02(40)]` | `[SP03(120), SP01(95), SP02(40)]` |
| SP04 (7) | Top 3: `[SP03(120), SP01(95), SP02(40)]` | `[SP03(120), SP01(95), SP02(40)]` |
| SP05 (95) | Top 3: `[SP03(120), SP01(95), SP05(95)]` | `[SP03(120), SP01(95), SP05(95)]` |
| SP06 (60) | Top 3: `[SP03(120), SP01(95), SP05(95)]` | `[SP03(120), SP01(95), SP05(95)]` |
