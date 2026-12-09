"""Danh sách liên kết đơn quản lý khách đặt cọc trước tại CellphoneS."""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có con trỏ đầu head và cuối tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Trả về danh sách theo dạng A -> B -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Đếm số khách bằng cách duyệt các node."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm khách vào cuối danh sách trong O(1)."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        self.tail.next = new_node
        self.tail = new_node

    def get(self, index):
        """Lấy giá trị tại chỉ số bắt đầu từ 0."""
        if not isinstance(index, int) or index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        current_index = 0
        while current is not None and current_index < index:
            current = current.next
            current_index += 1

        if current is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return current.value

    def insert_at(self, index, value):
        """Chèn node tại chỉ số từ 0 đến số node hiện tại."""
        if not isinstance(index, int) or index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value)

        if index == 0:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return

        previous = self.head
        current_index = 0
        while previous is not None and current_index < index - 1:
            previous = previous.next
            current_index += 1

        if previous is None or previous.next is None and current_index != index - 1:
            raise IndexError("Chỉ số ngoài phạm vi")
        if previous.next is None and current_index == index - 1:
            previous.next = new_node
            self.tail = new_node
            return

        new_node.next = previous.next
        previous.next = new_node

    def remove_at(self, index):
        """Xóa node tại chỉ số từ 0, trả về mã khách đã xóa."""
        if not isinstance(index, int) or index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == 0:
            removed = self.head
            self.head = removed.next
            if self.head is None:
                self.tail = None
            removed.next = None
            return removed.value

        previous = self.head
        current_index = 0
        while previous is not None and current_index < index - 1:
            previous = previous.next
            current_index += 1

        if previous is None or previous.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        removed = previous.next
        previous.next = removed.next
        if removed is self.tail:
            self.tail = previous
        removed.next = None
        return removed.value


def make_list():
    """Tạo danh sách mẫu gồm KH101 đến KH105."""
    customers = PreorderList()
    for number in range(101, 106):
        customers.add_last(f"KH{number}")
    return customers


def check_code(customers, text):
    """Chuẩn hóa và kiểm tra mã khách, đồng thời không cho mã trùng."""
    code = text.strip().upper()
    if len(code) != 5 or not code.startswith("KH") or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    """Đổi vị trí nhập từ bàn phím thành số nguyên hợp lệ."""
    try:
        position = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Vị trí phải là số nguyên")

    if position < 1 or position > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return position


def deposit(customers, text):
    """Nhận cọc và thêm khách mới vào cuối danh sách."""
    code = check_code(customers, text)
    position = customers.count() + 1
    customers.add_last(code)
    return code, position


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí do quản lý chọn."""
    code = check_code(customers, text)
    position = parse_position(position_text, customers.count() + 1)
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    """Hủy suất đặt cọc tại vị trí nhập từ bàn phím."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")

    position = parse_position(position_text, total)
    code = customers.remove_at(position - 1)
    return code, position


def page(customers, start_text):
    """Lấy tối đa ba khách từ vị trí bắt đầu, kèm vị trí trong danh sách."""
    start = parse_position(start_text, customers.count())
    result = []
    current = customers.head
    current_position = 1

    while current is not None and current_position < start:
        current = current.next
        current_position += 1

    while current is not None and len(result) < PAGE_SIZE:
        result.append((current_position, current.value))
        current = current.next
        current_position += 1

    return result
