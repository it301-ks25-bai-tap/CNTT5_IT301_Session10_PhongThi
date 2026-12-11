"""Đo thời gian move_all_to_backup với n = 25.000, 50.000, 100.000 bằng timeit."""
import timeit

from ai_phong_thi import move_all_to_backup
from phong_thi import ExamRoom

SIZES = (25000, 50000, 100000)


def make_waiting_room(n):
    """Tạo phòng thi có sẵn n thí sinh trong hàng chờ."""
    room = ExamRoom(capacity=2, log_size=5)
    for k in range(n):
        room.waiting.append(f"HV{k:06d}")
    return room


def measure(sizes=SIZES, repeats=3):
    """Đo thời gian trung bình (ms) của move_all_to_backup trên mỗi kích thước n."""
    rows = []
    prev_ms = None
    for n in sizes:
        total_sec = 0.0
        for _ in range(repeats):
            room = make_waiting_room(n)
            total_sec += timeit.timeit(lambda: move_all_to_backup(room), number=1)
        avg_ms = (total_sec / repeats) * 1000
        ratio = None if prev_ms is None else avg_ms / prev_ms
        rows.append((n, avg_ms, ratio))
        prev_ms = avg_ms
    return rows


if __name__ == "__main__":
    print("n | thời gian (ms) | tỉ lệ so với mức trước")
    for n, ms, ratio in measure():
        ratio_text = "-" if ratio is None else f"x{ratio:.2f}"
        print(f"{n} | {ms:.2f} | {ratio_text}")
