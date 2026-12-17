"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue."""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")
    q.enqueue("DG-333")

    # Bỏ đơn cuối hàng.
    assert q.roi_hang("DG-333") is True
    assert q.to_list() == ["DG-111", "DG-222"]
    assert q.size() == 2
    assert q.tail.value == "DG-222"

    # Nếu tail không được cập nhật, enqueue tiếp theo sẽ làm hỏng hàng.
    q.enqueue("DG-444")
    assert q.to_list() == ["DG-111", "DG-222", "DG-444"]
    assert q.size() == 3
    assert q.tail.value == "DG-444"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")

    # Bỏ đơn đầu hàng, đơn tiếp theo phải trở thành head.
    assert q.roi_hang("DG-111") is True
    assert q.to_list() == ["DG-222"]
    assert q.size() == 1
    assert q.head.value == "DG-222"

    # Kiểm tra hoạt động dequeue sau khi đơn đầu hàng rời hàng.
    assert q.dequeue() == "DG-222"
    assert q.is_empty() is True
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0
