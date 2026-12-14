# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Nguyễn Minh Thắng
Mã sinh viên: B24DTCN398

Quyết định: **giữ**, **sửa**, **loại bỏ**.
Bằng chứng: Các test test_em_ được bổ sung với sự hỗ trợ của ChatGPT.

| Hàm | Trường hợp biên em thử | Test em viết (AI hỗ trợ) | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| remove_all | Xóa node cuối | test_em_remove_tail | AttributeError | Sửa | Chuyển prev = prev.next vào else và cập nhật tail | Passed |
| remove_all | Hai node trùng liên tiếp | test_em_remove_consecutive | AssertionError: assert 1 == 2 | Sửa | Không di chuyển prev ngay sau khi xóa | Passed |
| count_with_prefix | Bảng rỗng, mọi node đều khớp | test_em_count_empty, test_em_count_consecutive_all | Passed | Giữ | Không phát hiện lỗi | Passed |
| oldest | Bảng rỗng | test_em_oldest_empty | AttributeError | Sửa | Kiểm tra tail is None trước khi lấy value | Passed |

Kết quả cuối cùng của `python -m pytest -q test_ai_bang_tin.py`:
19 passed (kiểm thử do ChatGPT hỗ trợ).

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?

Vì các test ban đầu chưa kiểm tra đầy đủ trường hợp biên
như xóa node cuối, hai node trùng liên tiếp và bảng rỗng.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi
và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: Yêu cầu ChatGPT phân tích lỗi, bổ sung test
  và sửa mã nguồn.

- Chỗ không đồng ý và bằng chứng: Không thể khẳng định
  mã đúng chỉ vì 4 test ban đầu đều xanh. Sau khi bổ
  sung test, phát hiện 5 test thất bại.

- Phạm vi sử dụng AI: ChatGPT hỗ trợ phần A, B và C
  trong lần sửa bổ sung. Phần A, B không đáp ứng AI-0.