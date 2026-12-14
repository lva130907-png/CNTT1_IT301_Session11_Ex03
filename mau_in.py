
"""Quản lý mẫu in và kiểm tra dấu ngoặc."""

PAIRS = {
    ")": "(",
    "]": "[",
    "}": "{",
}


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedStack:
    """Ngăn xếp triển khai bằng danh sách liên kết đơn."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        value = self.head.data
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.data

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size


def check_template(text):
    """Kiểm tra dấu ngoặc trong mẫu in, bỏ qua nội dung trong dấu nháy kép."""
    stack = LinkedStack()
    in_quotes = False
    quote_position = None

    for position, char in enumerate(text, start=1):
        if char == '"':
            if not in_quotes:
                in_quotes = True
                quote_position = position
            else:
                in_quotes = False
                quote_position = None
            continue

        if in_quotes:
            continue

        if char in "([{":
            stack.push((char, position))

        elif char in ")]}":
            if stack.is_empty():
                return f"Vị trí {position}: dấu '{char}' không có dấu mở"

            opening, opening_position = stack.pop()

            if opening != PAIRS[char]:
                return (
                    f"Vị trí {position}: dấu '{char}' không khớp với "
                    f"'{opening}' ở vị trí {opening_position}"
                )

    if in_quotes:
        return f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"

    if not stack.is_empty():
        opening, opening_position = stack.peek()
        return f"Vị trí {opening_position}: dấu '{opening}' chưa được đóng"

    return None


def is_balanced(text):
    """Trả về True nếu các dấu ngoặc hợp lệ."""
    return check_template(text) is None


def clean(text):
    """Chuẩn hóa và kiểm tra độ dài mẫu in."""
    text = text.strip()

    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")

    return text


def add_template(templates, text):
    """Thêm mẫu in nếu nội dung hợp lệ."""
    text = clean(text)
    error = check_template(text)

    if error is not None:
        raise ValueError(error)

    templates.append(text)
    return text


def make_templates():
    """Tạo danh sách mẫu in mặc định."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Mẫu in mặc định",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}',
    ]