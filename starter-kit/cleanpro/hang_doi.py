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

            raise IndexError("hàng đợi rỗg")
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
        node = Node(value)

        if self.tail is None:

            self.head = node
            self.tail = node
        else:

            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""

        if self.head is None:

            raise IndexError("hàng đợi rỗng ")
        
        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        if self.head is None:
            self.tail = None

        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Đơn giặt có mã đơn giặt value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        truoc = None
        current = self.head

        # Tìm node đầu tiên có value cần rời hàng.
        while current is not None and current.value != value:
            truoc = current
            current = current.next

        # Không tìm thấy: không thay đổi hàng.
        if current is None:
            return False

        # Gỡ node khỏi đầu hàng hoặc khỏi vị trí ở giữa/cuối hàng.
        if truoc is None:
            self.head = current.next
        else:
            truoc.next = current.next

        # Nếu gỡ node cuối, cập nhật tail để enqueue tiếp theo vẫn đúng.
        if current is self.tail:
            self.tail = truoc

        self._size -= 1
        return True
