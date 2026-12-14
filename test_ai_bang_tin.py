"""Kiểm thử bảng tin - Phần C (AI-2).
Các test bổ sung có sự hỗ trợ của ChatGPT.
"""

from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


# 4 test gốc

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


# Kiểm tra head, tail, size và nội dung bảng tin

def assert_board(board, ids):
    current = board.head
    last = None

    for nid in ids:
        assert current is not None
        assert current.value == nid
        last = current
        current = current.next

    assert current is None
    assert board.size == len(ids)
    assert board.tail is last

    if not ids:
        assert board.head is None
    else:
        assert board.tail.next is None


# 15 test bổ sung

def test_em_remove_empty():
    board = chain([])
    assert remove_all(board, "TB101") == 0
    assert_board(board, [])


def test_em_remove_head():
    board = chain(["TB101", "TB101", "KT1"])
    last = board.tail
    assert remove_all(board, "TB101") == 2
    assert_board(board, ["KT1"])
    assert board.head is last


def test_em_remove_tail():
    board = chain(["KT1", "TB101"])
    assert remove_all(board, "TB101") == 1
    assert_board(board, ["KT1"])


def test_em_remove_consecutive():
    board = chain(["KT1", "TB101", "TB101", "KT2"])
    assert remove_all(board, "TB101") == 2
    assert_board(board, ["KT1", "KT2"])


def test_em_remove_all_matching():
    board = chain(["TB101", "TB101"])
    assert remove_all(board, "TB101") == 2
    assert_board(board, [])


def test_em_remove_single():
    board = chain(["TB101"])
    assert remove_all(board, "TB101") == 1
    assert_board(board, [])


def test_em_remove_missing():
    board = chain(["KT1", "KT2"])
    assert remove_all(board, "TB101") == 0
    assert_board(board, ["KT1", "KT2"])


def test_em_remove_then_oldest():
    board = chain(["KT1", "TB101", "TB101"])
    assert remove_all(board, "TB101") == 2
    assert_board(board, ["KT1"])
    assert oldest(board) == "KT1"


def test_em_count_empty():
    board = chain([])
    assert count_with_prefix(board, "KT") == 0
    assert_board(board, [])


def test_em_count_head_tail():
    ids = ["KT1", "TB101", "KT2"]
    board = chain(ids)
    assert count_with_prefix(board, "KT") == 2
    assert_board(board, ids)


def test_em_count_consecutive_all():
    ids = ["KT1", "KT2", "KT3"]
    board = chain(ids)
    assert count_with_prefix(board, "KT") == 3
    assert_board(board, ids)


def test_em_count_no_match_and_empty_prefix():
    ids = ["TB101", "TB102"]
    board = chain(ids)
    assert count_with_prefix(board, "KT") == 0
    assert count_with_prefix(board, "") == 2
    assert_board(board, ids)


def test_em_oldest_empty():
    board = chain([])
    assert oldest(board) is None
    assert_board(board, [])


def test_em_oldest_single():
    board = chain(["TB101"])
    assert oldest(board) == "TB101"
    assert_board(board, ["TB101"])


def test_em_oldest_after_remove_all():
    board = chain(["TB101", "TB101"])
    assert remove_all(board, "TB101") == 2
    assert oldest(board) is None
    assert_board(board, [])