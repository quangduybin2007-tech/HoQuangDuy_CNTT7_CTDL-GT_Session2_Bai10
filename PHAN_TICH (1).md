# Phân tích và thiết kế: chuỗi ngày doanh thu tăng liên tiếp

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `longest_growth_streak(revenues)` | List các số nguyên hoặc số thực (`list[int]` hoặc `list[float]`) | Tuple `(độ dài, ngày bắt đầu, số lần so sánh)`, ngày bắt đầu tính từ 1. Ví dụ: `(4, 3, 8)` | Bẫy 1: `(1, 1, 4)`; bẫy 2: `(3, 1, 5)`; bẫy 3: `(4, 3, 5)`; bẫy 4: `(1, 1, 0)`; bẫy 5: `(0, None, 0)` |
| `streak_message(revenues)` | List các số nguyên hoặc số thực (`list[int]` hoặc `list[float]`) | Chuỗi `str`: Chuỗi tăng dài nhất: 4 ngày, từ ngày 3 đến ngày 6. | Bẫy 1 và 4: Chưa có hai ngày liên tiếp nào doanh thu tăng. Bẫy 2: Chuỗi tăng dài nhất: 3 ngày, từ ngày 1 đến ngày 3. Bẫy 3: Chuỗi tăng dài nhất: 4 ngày, từ ngày 3 đến ngày 6. Bẫy 5: Chưa có dữ liệu doanh thu. |

## 2. Các biến cần giữ và thời điểm cập nhật chuỗi dài nhất

| Biến | Ý nghĩa | Giá trị khởi tạo khi list không rỗng |
|---|---|---|
| `current_length` | Độ dài chuỗi tăng đang xét | 1 |
| `current_start` | Ngày bắt đầu chuỗi đang xét | 1 |
| `best_length` | Độ dài chuỗi tăng dài nhất đã gặp | 1 |
| `best_start` | Ngày bắt đầu chuỗi tăng dài nhất | 1 |
| `comparisons` | Số lần so sánh doanh thu hai ngày liền nhau | 0 |
| `i` | Chỉ số ngày đang xét trong list | 1 khi bắt đầu vòng lặp |

- Nếu list rỗng, trả về `(0, None, 0)` ngay lập tức.
- Duyệt từ chỉ số 1 đến cuối list. Mỗi vòng lặp tăng `comparisons` lên 1 và so sánh `revenues[i] > revenues[i - 1]`.
- Nếu doanh thu tăng, tăng `current_length` lên 1.
- Nếu doanh thu giảm hoặc bằng nhau, đặt `current_length = 1` và `current_start = i + 1`.
- Sau mỗi lần so sánh, nếu `current_length > best_length`, cập nhật `best_length = current_length` và `best_start = current_start`.
- Chỉ cập nhật khi dài hơn, không cập nhật khi bằng nhau, để giữ chuỗi xuất hiện sớm nhất (bẫy 2).
- Cập nhật ngay trong vòng lặp giúp ghi nhận chuỗi tăng đến ngày cuối mà không cần chờ chuỗi bị ngắt (bẫy 3).
- Hàm `streak_message` gọi `longest_growth_streak` một lần. Nếu độ dài bằng 0 hoặc 1 thì trả thông báo tương ứng; nếu lớn hơn 1 thì tính ngày kết thúc bằng `best_start + best_length - 1`.

## 3. Bảng chạy tay trên ví dụ ở mục 1

Input: `[12, 15, 15, 18, 21, 25, 20, 22, 30]`

| Ngày | Doanh thu | Tăng so với hôm trước? | `current_length` | `current_start` | `best_length` | `best_start` | `comparisons` |
|---|---|---|---|---|---|---|---|
| 1 | 12 | - | 1 | 1 | 1 | 1 | 0 |
| 2 | 15 | Có | 2 | 1 | 2 | 1 | 1 |
| 3 | 15 | Không (bằng nhau) | 1 | 3 | 2 | 1 | 2 |
| 4 | 18 | Có | 2 | 3 | 2 | 1 | 3 |
| 5 | 21 | Có | 3 | 3 | 3 | 3 | 4 |
| 6 | 25 | Có | 4 | 3 | 4 | 3 | 5 |
| 7 | 20 | Không (giảm) | 1 | 7 | 4 | 3 | 6 |
| 8 | 22 | Có | 2 | 7 | 4 | 3 | 7 |
| 9 | 30 | Có | 3 | 7 | 4 | 3 | 8 |

Kết quả: `(4, 3, 8)`.

Chuỗi tăng dài nhất: 4 ngày, từ ngày 3 đến ngày 6.

## 4. Mã giả

```text
HÀM longest_growth_streak(revenues):
    n ← độ dài của revenues
    NẾU n = 0:
        TRẢ VỀ (0, None, 0)

    current_length ← 1
    current_start ← 1
    best_length ← 1
    best_start ← 1
    comparisons ← 0

    CHO i TỪ 1 ĐẾN n - 1:
        comparisons ← comparisons + 1
        NẾU revenues[i] > revenues[i - 1]:
            current_length ← current_length + 1
        NGƯỢC LẠI:
            current_length ← 1
            current_start ← i + 1

        NẾU current_length > best_length:
            best_length ← current_length
            best_start ← current_start

    TRẢ VỀ (best_length, best_start, comparisons)
```

## 5. Độ phức tạp

| Cách làm | Thời gian | Bộ nhớ phụ | Số bước với 1.000 ngày tăng đều |
|---|---|---|---|
| Xét mọi ngày bắt đầu | O(n²) trong trường hợp xấu nhất | O(1) | 499.500 lần so sánh |
| Duyệt một lượt | O(n) | O(1) | 999 lần so sánh |

- Cách xét mọi ngày bắt đầu: số lần so sánh là `(n - 1) + (n - 2) + ... + 1 = n(n - 1)/2`. Với 1.000 ngày: `1000 × 999 / 2 = 499500`.
- Cách duyệt một lượt: vòng lặp chạy đúng `n - 1` lần với `n ≥ 1`. Với 1.000 ngày: `1000 - 1 = 999` lần so sánh. Nếu list rỗng thì không có phép so sánh nào.
- Cách duyệt một lượt sử dụng số phép so sánh bằng 1/500 cách xét mọi ngày bắt đầu, giảm 99,8%.
- Thuật toán chỉ sử dụng một số lượng cố định các biến đơn, không sắp xếp và không tạo list phụ nên bộ nhớ phụ là O(1).
- Hàm `streak_message` gọi hàm tìm chuỗi một lần và thực hiện thêm các thao tác đơn giản nên có thời gian O(n), bộ nhớ phụ O(1) theo mô hình tính toán thông thường.

## 6. Thêm chuỗi ngày giảm liên tiếp dài nhất

Nếu chỉ cần tìm chuỗi giảm, thay điều kiện `revenues[i] > revenues[i - 1]` bằng `revenues[i] < revenues[i - 1]`. Các bước khởi tạo, đặt lại chuỗi và cập nhật kết quả giữ nguyên. Hai ngày bằng nhau không được tính là giảm. Nếu có hai chuỗi giảm dài bằng nhau thì chọn chuỗi sớm hơn.

Nếu cần tìm đồng thời cả chuỗi tăng và chuỗi giảm, không cần duyệt thêm một lượt. Sử dụng thêm bốn biến `current_decrease_length`, `current_decrease_start`, `best_decrease_length`, `best_decrease_start` và khởi tạo tương tự nhóm biến chuỗi tăng.

Trong mỗi vòng lặp:

- Nếu doanh thu tăng: nối dài chuỗi tăng và đặt lại chuỗi giảm.
- Nếu doanh thu giảm: nối dài chuỗi giảm và đặt lại chuỗi tăng.
- Nếu doanh thu bằng nhau: đặt lại cả hai chuỗi.
- Sau đó cập nhật kết quả tốt nhất của mỗi chuỗi nếu độ dài hiện tại lớn hơn độ dài tốt nhất tương ứng.

Có thể tính `difference = revenues[i] - revenues[i - 1]` một lần rồi xét dấu của hiệu đối với dữ liệu số thông thường. Nếu dùng `if >` và `elif <` trực tiếp giữa hai doanh thu, có thể cần hai phép so sánh trên một cặp ngày; tuy nhiên vẫn chỉ duyệt một lượt. Phiên bản mở rộng vẫn có thời gian O(n) và bộ nhớ phụ O(1). Hàm tìm chuỗi tăng ban đầu giữ nguyên để đảm bảo đúng yêu cầu đếm phép so sánh của đề bài.
