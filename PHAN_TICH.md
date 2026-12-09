# Phân tích và thiết kế: CellphoneS Pre-order CLI

## 1. Input / Output

Danh sách lưu bằng linked list đơn. `head` trỏ khách ở vị trí 1, `tail` trỏ khách cuối. Vị trí nhập từ bàn phím bắt đầu từ 1; chỉ số của các phương thức trong lớp bắt đầu từ 0.

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| Xem toàn bộ | Chọn menu phụ `1` | In chuỗi `KH101 -> ... -> None` và `Tổng: n khách` | Menu phụ khác `1` hoặc `2`: `Lựa chọn không hợp lệ.` |
| Xem một trang | Chọn `2`, nhập vị trí bắt đầu | In tối đa 3 dòng gồm vị trí và mã khách | Không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; ngoài 1..n: `Lỗi: Vị trí phải từ 1 đến n`. Trang cuối có thể chỉ còn 1 hoặc 2 khách. |
| Khách đặt cọc | Mã khách | Chuẩn hóa mã thành chữ hoa, thêm cuối; in mã và vị trí n+1 | Sai định dạng: `Lỗi: Mã khách phải có dạng KH và 3 chữ số`; trùng mã: `Lỗi: Khách <mã> đã có trong danh sách`. Mã được kiểm tra trước khi thêm. |
| Chèn khách ưu tiên | Mã khách, vị trí 1..n+1 | Chèn tại vị trí yêu cầu; in mã và vị trí | Mã sai/trùng được báo trước khi kiểm tra vị trí. Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; ngoài giới hạn: `Lỗi: Vị trí phải từ 1 đến n+1`. |
| Hủy suất | Vị trí 1..n | Xóa khách tại vị trí, in mã khách và vị trí vừa hủy | Danh sách rỗng: `Lỗi: Danh sách đặt cọc đang trống`; vị trí sai kiểu hoặc ngoài giới hạn dùng thông báo tương ứng. Hủy vị trí n phải cập nhật `tail`. |
| Menu chính | Số từ 1 đến 5 | Thực hiện chức năng đã chọn | Giá trị khác 1..5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Chương trình tiếp tục chạy. Chọn 5: `Đã lưu danh sách đặt cọc. Tạm biệt!` |

### Quy tắc kiểm tra dữ liệu

- Mã khách được bỏ khoảng trắng ở hai đầu và chuyển thành chữ hoa.
- Mã hợp lệ có đúng dạng `KH` theo sau bởi 3 chữ số, ví dụ `kh106` thành `KH106`.
- Không cho phép mã đã tồn tại.
- Vị trí người dùng nhập là số nguyên trong khoảng hợp lệ. Các giới hạn luôn dựa trên số khách hiện tại.
- Các hàm nghiệp vụ chỉ xử lý dữ liệu và trả kết quả hoặc phát sinh lỗi; không gọi `input()` hay `print()`.

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu `KH101` đến `KH105`.
2. In menu chính và nhận lựa chọn.
3. Nếu chọn xem danh sách, hiện menu phụ:
   - Toàn bộ: gọi `to_text()` và `count()`.
   - Một trang: kiểm tra vị trí, duyệt đến node bắt đầu, lấy tối đa 3 node.
4. Nếu khách đặt cọc: kiểm tra mã, lấy vị trí cuối mới là `count()+1`, gọi `add_last()`.
5. Nếu chèn ưu tiên: kiểm tra mã trước, kiểm tra vị trí 1..n+1, gọi `insert_at(position-1, code)`.
6. Nếu hủy: kiểm tra danh sách rỗng, kiểm tra vị trí 1..n, gọi `remove_at(position-1)`.
7. Bắt lỗi dữ liệu tại menu, in thông báo và quay lại menu chính. Chỉ lựa chọn 5 mới kết thúc chương trình.

### Mã giả cho thao tác chèn

```text
insert_at(index, value):
    nếu index không thuộc 0..n: báo lỗi
    tạo new_node
    nếu index == 0:
        new_node.next = head
        head = new_node
        nếu tail đang rỗng: tail = new_node
    ngược lại:
        duyệt đến node đứng trước vị trí index
        new_node.next = previous.next
        previous.next = new_node
        nếu new_node.next là None: tail = new_node
```

### Mã giả cho thao tác hủy

```text
remove_at(index):
    nếu index không thuộc 0..n-1: báo lỗi
    nếu index == 0:
        removed = head
        head = head.next
        nếu head là None: tail = None
    ngược lại:
        duyệt đến node đứng trước vị trí index
        removed = previous.next
        previous.next = removed.next
        nếu removed là tail: tail = previous
    trả về removed.value
```

## 3. Sơ đồ con trỏ khi chèn và hủy

Ký hiệu `A -> B` nghĩa là `A.next` trỏ đến `B`. Mũi tên `None` là node cuối.

### Chèn vào vị trí 1

Trước:

```text
head
 ↓
 A -> B -> C -> None
           ↑
          tail
```

Tạo `X`, gán `X.next = head`, rồi `head = X`.

Sau:

```text
head
 ↓
 X -> A -> B -> C -> None
                ↑
               tail
```

Chỉ `head` đổi. `tail` giữ nguyên. Nếu danh sách ban đầu rỗng, `head` và `tail` cùng trỏ đến `X`.

### Chèn vào giữa, ví dụ vị trí 3

Trước:

```text
head
 ↓
 A -> B --------> C -> D -> None
      ↑
   previous
```

Đặt `X.next = previous.next`, sau đó `previous.next = X`.

Sau:

```text
head
 ↓
 A -> B -> X -> C -> D -> None
                     ↑
                    tail
```

Chỉ `B.next` và `X.next` được gán lại; `head`, `tail` không đổi.

### Chèn vào vị trí n+1 (cuối)

Trước:

```text
head
 ↓
 A -> B -> C -> None
           ↑
          tail
```

Đặt `tail.next = X`, sau đó `tail = X`.

Sau:

```text
head
 ↓
 A -> B -> C -> X -> None
                ↑
               tail
```

Node cũ cuối `C.next` đổi từ `None` sang `X`; `tail` chuyển sang `X`.

### Hủy vị trí n (khách cuối)

Trước:

```text
head
 ↓
 A -> B -> C -> D -> None
           ↑    ↑
       previous tail
```

Lấy `removed = previous.next`, đặt `previous.next = removed.next` (lúc này là `None`), rồi `tail = previous`.

Sau:

```text
head
 ↓
 A -> B -> C -> None
           ↑
          tail
```

`C.next` vẫn là `None`; `tail` lùi từ `D` về `C`. Nếu hủy node duy nhất, cả `head` và `tail` đều phải thành `None`.

## 4. Số node phải đi qua và Big-O

Với vị trí k tính từ 1, thao tác ở đầu không cần duyệt node trước đó. Để tìm node đứng trước vị trí k, danh sách liên kết đơn phải đi từ `head` qua tối đa k-1 node.

| Phương thức | Số node đi qua | Big-O |
|---|---:|---:|
| `get(index)` | Tối đa index+1 node | O(k), xấu nhất O(n) |
| `insert_at(index, value)` | 0 node nếu chèn đầu; tối đa index node để tìm node đứng trước | O(k), xấu nhất O(n) |
| `remove_at(index)` | 0 node nếu xóa đầu; tối đa index node để tìm node đứng trước | O(k), xấu nhất O(n) |
| `page(start)` | Đếm n node để xác thực giới hạn, sau đó đi đến vị trí start và đọc tối đa 3 node | O(n) |

`add_last()` là O(1) vì có sẵn `tail`: không cần duyệt từ đầu để tìm node cuối.

## 5. So sánh với list Python

- Chèn đầu linked list: tạo node mới, cho `new_node.next = head`, cập nhật `head`. Không phải dịch chuyển các phần tử nên O(1).
- Chèn đầu list Python: các phần tử hiện có phải dịch sang phải để tạo chỗ trống, nên O(n).
- Tuy nhiên, linked list muốn chèn/xóa ở vị trí k bất kỳ vẫn phải duyệt từ `head` để tìm node đứng trước, O(k). List Python truy cập theo chỉ số O(1), nhưng chèn/xóa ở giữa hoặc đầu thường phải dịch chuyển phần tử O(n).
- `head` và `tail` giúp thêm cuối O(1), đồng thời việc hủy node cuối phải tìm node đứng trước nên vẫn O(n) với danh sách liên kết đơn.
