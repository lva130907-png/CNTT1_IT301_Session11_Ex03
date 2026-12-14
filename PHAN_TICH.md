
# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `LinkedStack` | Dữ liệu bất kỳ | Thêm, lấy, xem phần tử đầu ngăn xếp | `IndexError("ngăn xếp rỗng")` khi pop hoặc peek lúc rỗng |
| `check_template` | Chuỗi `str` | Trả về `None` nếu hợp lệ | Thông báo dấu đóng không có dấu mở, dấu ngoặc không khớp, dấu mở chưa đóng hoặc dấu nháy kép chưa đóng |
| `is_balanced` | Chuỗi `str` | Trả về `True` nếu hợp lệ | Trả về `False` nếu không hợp lệ |
| `clean` | Chuỗi `str` | Trả về chuỗi đã loại bỏ khoảng trắng đầu và cuối | `ValueError("Mẫu in phải có từ 1 đến 200 ký tự")` |
| `add_template` | Danh sách `list` và chuỗi `str` | Thêm mẫu hợp lệ vào danh sách | `ValueError` kèm thông báo lỗi kiểm tra mẫu hoặc độ dài |
| `make_templates` | Không có | Trả về danh sách mẫu in mặc định | Không có |
| `main` | Lựa chọn và nội dung nhập từ bàn phím | Hiển thị danh sách, thêm mẫu, kiểm tra mẫu hoặc thoát | Lựa chọn không hợp lệ, lỗi nội dung mẫu |

## 2. Luồng chương trình

- Khởi tạo danh sách mẫu in bằng `make_templates`
- Hiển thị menu và nhận lựa chọn từ người dùng
- Chọn 1: hiển thị danh sách mẫu in
- Chọn 2: nhập mẫu, làm sạch dữ liệu, kiểm tra dấu ngoặc và thêm nếu hợp lệ
- Chọn 3: nhập mẫu cần kiểm tra, trả về kết quả hợp lệ hoặc thông báo lỗi chi tiết
- Chọn 4: kết thúc chương trình
- Khi gặp lựa chọn sai, thông báo lỗi và tiếp tục hiển thị menu

## 3. Chạy tay check_template

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `Khách: {ten_khach} - Đơn [ma_don]` | `{` (8), `}` (19), `[` (27), `]` (34) | `{` → rỗng → `[` → rỗng | Hợp lệ |
| `Giảm (10%]` | `(` (6), `]` (10) | `(` → rỗng khi kiểm tra dấu đóng | Không hợp lệ, dấu `]` không khớp với `(` |
| `" (in nguyên văn" [ma_km]` | Dấu ngoặc trong nháy kép được bỏ qua, `[` và `]` được kiểm tra | `[` → rỗng | Hợp lệ |

## 4. Big-O, bộ nhớ

- `push`, `pop`, `peek`, `is_empty`, `size`: O(1)
- `check_template`: O(n), với n là độ dài chuỗi
- `is_balanced`: O(n)
- `clean`: O(n)
- `add_template`: O(n) do kiểm tra chuỗi
- Bộ nhớ phụ của `check_template`: O(n) trong trường hợp xấu nhất do Stack lưu các dấu mở
- `LinkedStack` sử dụng danh sách liên kết đơn, không dùng list làm ngăn xếp