"""Bo kiem thu tu dong cho Bai 6: Hang cho pha che The Coffee House."""

import subprocess
import sys
from hang_cho_pha import (
    add_order,
    benchmark_sorts,
    format_queue,
    insertion_sort_orders,
    make_orders,
    selection_sort_orders,
    serve_next_order,
)


def test_1_sorting_and_immutability():
    """Muc 1: Kiem tra sap xep dung thu tu va khong sua hang cho goc."""
    orders = make_orders()
    snapshot = [o[:] for o in orders]

    ins_sorted = insertion_sort_orders(orders)
    sel_sorted = selection_sort_orders(orders)
    assert orders == snapshot, "Hang cho goc bi thay doi!"
    expected_ids = ["CH101", "CH104", "CH102", "CH103", "CH105"]
    assert [o[0] for o in ins_sorted] == expected_ids
    assert [o[0] for o in sel_sorted] == expected_ids

    output = format_queue(orders)
    assert "1. 08:05 | CH101 | Cà phê sữa đá" in output
    assert "2. 08:06 | CH104 | Bạc xỉu" in output
    assert "3. 08:07 | CH102 | Trà đào" in output
    assert "4. 08:07 | CH103 | Latte" in output
    print("[DAT] Muc 1: Insertion/Selection sort dung thu tu & khong sua goc")


def test_2_add_order_and_edge_cases():
    """Muc 2: Kiem tra nhan don, chuan hoa va bat loi du lieu."""
    orders = make_orders()
    assert add_order(orders, "ch106", "08:03", "Matcha") == "CH106"

    cases = [
        ("AB123", "08:10", "Trà sữa", "Mã đơn phải có dạng CH và 3 chữ số"),
        ("CH101", "08:10", "Trà sữa", "Mã đơn đã có: CH101"),
        ("CH107", "6:30", "Espresso", "Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00"),
        ("CH108", "22:01", "Espresso", "Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00"),
        ("CH109", "09:00", "   ", "Tên món không được để trống"),
    ]
    for raw_id, raw_time, raw_drink, expected_msg in cases:
        try:
            add_order(orders, raw_id, raw_time, raw_drink)
            raise AssertionError(f"Khong nem loi cho {(raw_id, raw_time, raw_drink)}")
        except ValueError as exc:
            assert str(exc) == expected_msg, f"Nhan '{exc}', mong doi '{expected_msg}'"
    print("[DAT] Muc 2: Nhan don, chuan hoa va thong bao loi")


def test_3_serve_and_empty_queue():
    """Muc 3: Kiem tra pha xong don som nhat va hang cho rong."""
    orders = make_orders()
    first = serve_next_order(orders)
    assert first == ["CH101", "08:05", "Cà phê sữa đá"]
    assert len(orders) == 4

    for _ in range(4):
        serve_next_order(orders)
    assert format_queue(orders) == "Không có đơn chờ"

    try:
        serve_next_order(orders)
        raise AssertionError("Khong nem loi khi hang cho rong")
    except ValueError as exc:
        assert str(exc) == "Không có đơn chờ"
    print("[DAT] Muc 3: Pha don som nhat & xu ly hang cho rong")


def test_4_benchmark():
    """Muc 4: Kiem tra so do Insertion nhanh hon Selection tren du lieu gan xep."""
    results = benchmark_sorts((1000, 2000, 4000))
    assert len(results) == 3
    for n, ins_ms, sel_ms, copy_bytes in results:
        assert ins_ms < sel_ms, f"Voi n={n}, Insertion ({ins_ms}) khong nhanh hon Selection ({sel_ms})"
        assert copy_bytes > 0
    print("[DAT] Muc 4: So do Insertion nhanh hon Selection & ban chep byte hop le")


def test_5_cli_integration():
    """Muc 5: Chay thu main.py voi chuoi dau vao co ca du lieu sai."""
    inputs = "\n".join([
        "1",
        "2", "ch106", "08:03", "Matcha",
        "2", "CH101", "08:10", "Trà sữa",
        "2", "CH107", "6:30", "Espresso",
        "3",
        "9",
        "5",
    ]) + "\n"
    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        capture_output=True,
        check=True,
        encoding="utf-8",
    )
    out = proc.stdout
    assert "1. 08:05 | CH101 | Cà phê sữa đá" in out
    assert "Đã nhận CH106" in out
    assert "Lỗi: Mã đơn đã có: CH101" in out
    assert "Lỗi: Giờ đặt phải có dạng HH:MM từ 07:00 đến 22:00" in out
    assert "Mời nhận CH106: Matcha (đặt lúc 08:03)" in out
    print("[DAT] Muc 5: Kiem thu tich hop CLI main.py")


if __name__ == "__main__":
    test_1_sorting_and_immutability()
    test_2_add_order_and_edge_cases()
    test_3_serve_and_empty_queue()
    test_4_benchmark()
    test_5_cli_integration()
    print("\n=> TAT CA 5 MUC DEU DAT!")
