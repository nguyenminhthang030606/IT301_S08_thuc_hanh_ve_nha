"""Test do AI viết kèm ai_bang_tin.py. Chạy: python -m pytest -q test_ai_bang_tin.py"""
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    """Tạo bảng tin bằng cách nối node có sẵn (không cần post), gán head, tail, size."""
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


def test_em_remove_tail():
    board = chain(["TB101", "TB102"])
    assert remove_all(board, "TB102") == 1
    assert board.to_text() == "TB101 -> None"
    assert board.size == 1
    assert board.tail is board.head
    assert board.tail.next is None


def test_em_remove_adjacent():
    board = chain(["KT1", "TB101", "TB101", "KT2"])
    assert remove_all(board, "TB101") == 2
    assert board.to_text() == "KT1 -> KT2 -> None"
    assert board.size == 2
    assert board.tail.value == "KT2"
    assert board.tail.next is None


def test_em_remove_all_matching():
    board = chain(["TB101", "TB101"])
    assert remove_all(board, "TB101") == 2
    assert board.to_text() == "None"
    assert board.size == 0
    assert board.head is None
    assert board.tail is None


def test_em_remove_empty():
    board = chain([])
    assert remove_all(board, "TB101") == 0
    assert board.size == 0
    assert board.head is None
    assert board.tail is None


def test_em_remove_head():
    board = chain(["TB101", "TB101", "KT1"])
    assert remove_all(board, "TB101") == 2
    assert board.to_text() == "KT1 -> None"
    assert board.size == 1
    assert board.head is board.tail
    assert board.tail.next is None


def test_em_count_prefix_edges():
    assert count_with_prefix(chain([]), "KT") == 0
    assert count_with_prefix(chain(["KT1", "KT2", "TB101", "KT3"]), "KT") == 3
    assert count_with_prefix(chain(["KT1", "KT2"]), "KT") == 2
    assert count_with_prefix(chain(["TB101"]), "KT") == 0
    assert count_with_prefix(chain(["TB101", "KT1"]), "") == 2


def test_em_oldest_empty():
    assert oldest(chain([])) is None


def test_em_oldest_single():
    assert oldest(chain(["TB101"])) == "TB101"
