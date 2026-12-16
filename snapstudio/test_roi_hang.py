"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục snapstudio: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_cap_doi_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DC-1")
    q.enqueue("DC-2")
    q.enqueue("DC-3")
    assert q.roi_hang("DC-3") is True
    q.enqueue("DC-4")
    assert q.to_list() == ["DC-1", "DC-2", "DC-4"]
    assert q.size() == 3


def test_roi_cap_doi_dau_hang():
    q = LinkedQueue()
    q.enqueue("DC-1")
    q.enqueue("DC-2")
    assert q.roi_hang("DC-1") is True
    assert q.dequeue() == "DC-2"
    assert q.is_empty()
