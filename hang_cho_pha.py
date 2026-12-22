"""Module xu ly nghiep vu hang cho pha che cua The Coffee House."""

import random
import sys
import timeit


def make_orders():
    """Tra ve danh sach 5 don mau [ma_don, gio_dat, ten_mon]."""
    return [
        ["CH101", "08:05", "Cà phê sữa đá"],
        ["CH102", "08:07", "Trà đào"],
        ["CH103", "08:07", "Latte"],
        ["CH104", "08:06", "Bạc xỉu"],
        ["CH105", "08:10", "Cold brew"],
    ]


def normalize_order_id(raw_order_id):
    """Chuan hoa va kiem tra ma don (dang CH + 3 chu so)."""
    order_id = raw_order_id.strip().upper()
    if len(order_id) != 5 or not order_id.startswith("CH") or not order_id[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng CH và 3 chữ số")
    return order_id


def normalize_time(raw_time):
    """Kiem tra dinh dang gio HH:MM trong khoang 07:00 den 22:00."""
    order_time = raw_time.strip()
    if len(order_time) != 5 or order_time[2] != ":":
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    hour_str, minute_str = order_time[:2], order_time[3:]
    if not (hour_str.isdigit() and minute_str.isdigit()):
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    hour = int(hour_str)
    minute = int(minute_str)
    if minute < 0 or minute > 59:
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    total_minutes = hour * 60 + minute
    if total_minutes < 7 * 60 or total_minutes > 22 * 60:
        raise ValueError("Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00")
    return order_time


def normalize_drink(raw_drink):
    """Kiem tra ten mon khong duoc de trong."""
    drink = raw_drink.strip()
    if not drink:
        raise ValueError("Tên món không được để trống")
    return drink


def order_key(order):
    """Tao khoa so sanh 2 tieu chi: gio dat tang dan, cung gio thi ma don tang dan."""
    order_id, order_time, _ = order
    return (order_time, order_id)


def insertion_sort_orders(orders):
    """Sap xep ban sao danh sach don bang thuat toan Insertion sort."""
    copied = [o[:] for o in orders]
    for i in range(1, len(copied)):
        current = copied[i]
        current_key = order_key(current)
        j = i - 1
        while j >= 0 and order_key(copied[j]) > current_key:
            copied[j + 1] = copied[j]
            j -= 1
        copied[j + 1] = current
    return copied


def selection_sort_orders(orders):
    """Sap xep ban sao danh sach don bang thuat toan Selection sort."""
    copied = [o[:] for o in orders]
    n = len(copied)
    for i in range(n - 1):
        min_idx = i
        min_key = order_key(copied[i])
        for j in range(i + 1, n):
            j_key = order_key(copied[j])
            if j_key < min_key:
                min_idx = j
                min_key = j_key
        if min_idx != i:
            copied[i], copied[min_idx] = copied[min_idx], copied[i]
    return copied


def format_queue(orders):
    """Tra ve chuoi hien thi hang cho pha che (khong sua danh sach goc)."""
    if not orders:
        return "Không có đơn chờ"
    ordered = insertion_sort_orders(orders)
    lines = []
    for idx, (order_id, order_time, drink) in enumerate(ordered, start=1):
        lines.append(f"{idx}. {order_time} | {order_id} | {drink}")
    return "\n".join(lines)


def add_order(orders, raw_order_id, raw_time, raw_drink):
    """Kiem tra hop le va them don moi vao hang cho."""
    order_id = normalize_order_id(raw_order_id)
    for existing_id, _, _ in orders:
        if existing_id == order_id:
            raise ValueError(f"Mã đơn đã có: {order_id}")

    order_time = normalize_time(raw_time)
    drink = normalize_drink(raw_drink)
    orders.append([order_id, order_time, drink])
    return order_id


def serve_next_order(orders):
    """Lay don som nhat theo thu tu uu tien ra khoi hang cho va tra ve don do."""
    if not orders:
        raise ValueError("Không có đơn chờ")
    ordered = insertion_sort_orders(orders)
    earliest = ordered[0]
    for i, item in enumerate(orders):
        if item[0] == earliest[0]:
            orders.pop(i)
            break
    return earliest


def make_nearly_sorted_orders(n, swaps=5, seed=42):
    """Tao n don gan nhu da xep xong theo gio dat, chi hoan doi vai cap."""
    rng = random.Random(seed)
    orders = []
    start_minutes = 7 * 60
    max_span = 15 * 60  # 07:00 den 22:00
    for i in range(n):
        total = start_minutes + (i * max_span) // max(n, 1)
        hh = total // 60
        mm = total % 60
        order_id = f"CH{i % 1000:03d}"
        orders.append([order_id, f"{hh:02d}:{mm:02d}", "Cà phê sữa đá"])

    for _ in range(swaps):
        idx = rng.randint(0, max(0, n - 2))
        orders[idx], orders[idx + 1] = orders[idx + 1], orders[idx]
    return orders


def benchmark_sorts(sizes=(1000, 2000, 4000)):
    """Do thoi gian Insertion sort, Selection sort (ms) va dung luong ban chep (byte)."""
    results = []
    for n in sizes:
        sample = make_nearly_sorted_orders(n)
        ins_ms = timeit.timeit(lambda: insertion_sort_orders(sample), number=1) * 1000
        sel_ms = timeit.timeit(lambda: selection_sort_orders(sample), number=1) * 1000
        copied = [o[:] for o in sample]
        copy_bytes = sys.getsizeof(copied)
        results.append((n, ins_ms, sel_ms, copy_bytes))
    return results


def format_benchmark_table(results):
    """Dinh dang bang so do dung mau de bai."""
    lines = ["n | Insertion (ms) | Selection (ms) | bản chép (byte)"]
    for n, ins_ms, sel_ms, copy_bytes in results:
        lines.append(f"{n} | {ins_ms:.1f} | {sel_ms:.1f} | {copy_bytes}")
    return "\n".join(lines)
