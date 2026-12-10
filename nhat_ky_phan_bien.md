# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Bản nháp có hỗ trợ AI. Các kết quả dưới đây được chạy thực tế trong môi trường của ChatGPT; sinh viên cần chạy lại trên máy mình và tự xác nhận quyết định trước khi nộp.

| Hàm | Trường hợp biên em thử | Test bổ sung | Kết quả với bản AI | Quyết định đề xuất | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `remove_all` | Rỗng; xóa đầu, cuối; hai mã trùng liên tiếp; mọi mã trùng | `test_em_remove_empty`, `test_em_remove_head`, `test_em_remove_tail`, `test_em_remove_adjacent`, `test_em_remove_all_matching` | Đỏ ở test xóa cuối (`AttributeError: 'NoneType' object has no attribute 'next'`) và test trùng liền nhau (`AssertionError: assert 1 == 2`); 3 test còn lại xanh | Sửa | Dòng `prev = prev.next` chạy cả khi vừa xóa node, làm bỏ sót node hoặc đưa prev về None. Chỉ tiến prev trong nhánh else, cập nhật tail nếu node bị xóa là tail. | 5 test xanh |
| `count_with_prefix` | Rỗng; đầu/cuối; trùng liên tiếp; tất cả khớp; không khớp; prefix rỗng | `test_em_count_prefix_edges` | Xanh | Giữ | Vòng lặp duyệt đủ node, kiểm tra startswith và không thay đổi bảng. | Xanh |
| `oldest` | Bảng rỗng; một node | `test_em_oldest_empty`, `test_em_oldest_single` | Bảng rỗng đỏ (`AttributeError: 'NoneType' object has no attribute 'value'`); một node xanh | Sửa | `return board.tail.value` truy cập thuộc tính khi tail là None. Kiểm tra tail trước khi đọc value. | 2 test xanh |

Kết quả chạy `python -m pytest -q test_ai_bang_tin.py`:
- Trước khi bổ sung test: 4 passed.
- Sau khi bổ sung test, trước khi sửa: 3 failed, 9 passed.
- Sau khi sửa: 12 passed.

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?

Các test cũ không bao phủ trường hợp xóa node cuối, xóa hai node khớp liên tiếp và lấy thông báo cũ nhất từ bảng rỗng. Test xanh chỉ chứng minh các trường hợp đã kiểm tra cho kết quả đúng.

## Sử dụng AI

- Câu lệnh: Gửi toàn bộ đề bài “Bài thực hành về nhà: Bảng tin thông báo khóa học”, yêu cầu “làm giúp tôi bài sau”, sau đó gửi ZIP starter để phân tích phần C.
- AI hỗ trợ: đọc mã, bổ sung test, chạy pytest, đề xuất sửa hai hàm và tạo bản nháp nhật ký này.
- Chỗ em không đồng ý với câu trả lời và bằng chứng: [Sinh viên tự điền sau khi đọc, chạy lại và phản biện đề xuất; không giả định đã có bất đồng.]

## Lưu ý về bản tham khảo đầy đủ

Phần A và B trong bản ZIP này cũng do AI hỗ trợ viết theo yêu cầu tiếp theo “làm giúp tôi bài đó”. Vì vậy bản này không đáp ứng quy định AI-0 của hai phần đó; chỉ dùng để tham khảo, không trình bày như bài tự làm.
