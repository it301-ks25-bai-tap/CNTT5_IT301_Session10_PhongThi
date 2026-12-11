# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Lâm Nhựt Hải Đăng  Mã sinh viên: N25DTCN007

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Thứ tự nhật ký và ghi đè khi đầy `log_size=3` | `test_em_note_order_and_eviction` | FAIL (`['DEN HV2002', 'DEN HV2001'] != ['DEN HV2001', 'DEN HV2002']`) | **sửa** | Dòng 10 `room.log.appendleft(text)` $\rightarrow$ sửa thành `room.log.append(text)` để ghi vào đầu mới (bên phải) | PASS (`['DEN HV2002', 'VAO HV2001', 'SU_CO HV2001']`) |
| `peek_next` | Hàng chờ rỗng | `test_em_peek_next_empty` | FAIL (`IndexError: deque index out of range`) | **sửa** | Dòng 15 `return room.waiting[0]` $\rightarrow$ thêm kiểm tra `if not room.waiting: return None` | PASS (`None`) |
| `move_all_to_backup` | Hàng chờ rỗng và hàng chờ dài (`25k–100k`) | `test_em_move_all_to_backup_empty_and_fast`, `do_thoi_gian.py` | Đúng kết quả nhưng chậm $O(n^2)$ (`993.09 ms` ở `100.000`, tăng ~`x3.8` khi gấp đôi) | **loại bỏ** | Bỏ `list(room.waiting)` + `queue.pop(0)` (dòng 23–27); viết lại dùng `while room.waiting: moved.append(room.waiting.popleft())` ($O(n)$) | PASS (`10.23 ms` ở `100.000`, tăng tuyến tính ~`x2.0`) |
| `waiting_position` | Hàng chờ rỗng, trùng mã, đầu/cuối hàng | `test_em_waiting_position_edges` | PASS (`None`, `1`, `2`) | **giữ** | Không sửa (đúng mọi biên, $O(n)$ thời gian, $O(1)$ bộ nhớ phụ) | PASS |

Bảng số đo `move_all_to_backup` (chép từ máy em, Python 3.12.10 Windows AMD64; đo bằng `do_thoi_gian.py`):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---:|---|---:|---|
| 25 000 | 70.36 | - | 2.58 | - |
| 50 000 | 267.26 | x3.80 | 5.33 | x2.07 |
| 100 000 | 993.09 | x3.72 | 10.23 | x1.92 |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: `8 passed` (`test_phong_thi.py`: `8 passed`).

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Bốn test AI viết sẵn chỉ kiểm tra sự tồn tại phần tử (`in`) thay vì thứ tự nhật ký, không kiểm tra hàng chờ rỗng ở `peek_next`, và chỉ chạy dữ liệu nhỏ (`n = 3`) nên không lộ lỗi $O(n^2)$ của `list.pop(0)`.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: "Rà soát 4 hàm trong `ai_phong_thi.py` theo quy ước của `ExamRoom` (Session 10), tìm các lỗi biên khi rỗng/đầy và lỗi độ phức tạp khi hàng chờ lớn, viết test `test_em_` chứng minh lỗi và đo thời gian bằng `timeit`."
- Chỗ không đồng ý và bằng chứng: Không đồng ý với lời giải thích trong docstring của bản AI gốc rằng dùng `appendleft` trong `note` giúp đọc nhật ký tiện hơn và `4 passed` là đã đạt. Bằng chứng là `test_em_note_order_and_eviction` đỏ do đảo ngược thứ tự `room.log` (làm `maxlen` bỏ nhầm dòng mới thay vì dòng cũ nhất), `test_em_peek_next_empty` văng `IndexError` khi hàng rỗng, và `do_thoi_gian.py` chứng minh bản AI tốn `993.09 ms` ($O(n^2)$) tại `n = 100.000` so với `10.23 ms` ($O(n)$) sau khi đổi sang `deque.popleft()`.
