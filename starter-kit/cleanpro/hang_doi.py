"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng đơn giặt chờ giặt của tiệm CleanPro.

Đơn giặt đến trước được giặt trước. Mỗi phần tử trong hàng là mã đơn giặt (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (đơn giặt sắp được giặt)
        self.tail = None    # node cuối hàng (đơn giặt vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        # HOAN_THIEN
        self.tail = append()

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        return self.head == self.value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        pass

def roi_hang(self, value):
    """Xóa node đầu tiên có giá trị value."""

    # Trường hợp 1: Hàng rỗng
    if self.head is None:
        return False

    # Trường hợp 2: Node cần xóa nằm ở đầu hàng
    if self.head.value == value:
        self.head = self.head.next
        self._size -= 1

        # Nếu xóa node cuối cùng thì tail cũng phải None
        if self.head is None:
            self.tail = None

        return True

    # Trường hợp 3: Tìm node cần xóa ở giữa hoặc cuối
    current = self.head

    while current.next is not None:
        if current.next.value == value:
            # Bỏ qua node cần xóa
            current.next = current.next.next
            self._size -= 1

            # Nếu node bị xóa là node cuối thì cập nhật tail
            if current.next is None:
                self.tail = current

            return True

        current = current.next

    # Không tìm thấy mã đơn giặt
    return False
