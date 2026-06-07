blood_inventory = [
    "BL001|Nguyen Van A|O+|250|31/12/2026",
    "BL002|Tran Thi B|A-|350|15/11/2026",
    "BL003|Le Van C|AB+|250|20/10/2026"
]


def clean_name(name):
    return name.replace("-", " ").strip().title()


def find_index(inv, code):
    code = code.strip().upper()
    for i, item in enumerate(inv):
        if item.startswith(code):
            return i
    return -1


def display_inventory(inv):
    if not inv:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("DANH SÁCH KHO MÁU")
    print("Mã | Người Hiến | Nhóm | Thể Tích | Hạn")

    total = 0

    for i, item in enumerate(inv):
        parts = item.split("|")
        volume = int(parts[3])
        total += volume
        print(f"{parts[0]} | {parts[1]} | {parts[2]} | {parts[3]} ml | {parts[4]}")

    print("Tổng thể tích máu trong kho:", total)


def add_blood_bag(inv):
    code = input("Nhập mã túi máu mới: ").strip().upper()
    if not code:
        print("Mã túi máu không được để trống!")
        return

    if any(x.startswith(code) for x in inv):
        print(f"Lỗi: Mã túi máu {code} đã tồn tại!")
        return

    name = input("Nhập tên người hiến: ").strip()
    if not name:
        print("Tên người hiến không được để trống!")
        return
    name = clean_name(name)

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()
    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    record = "|".join([code, name, blood_type, volume, expiry])
    inv.append(record)
    print(f"Thành công: Đã nhập túi máu {code} vào kho!")
    print(record)


def update_expiry(inv):
    code = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if not code:
        print("Mã túi máu không được để trống!")
        return

    idx = find_index(inv, code)

    if idx == -1:
        print(f"Lỗi: Không tìm thấy túi máu {code} trong kho!")
        return

    parts = inv[idx].split("|")

    new_date = input("Nhập ngày hết hạn mới: ").strip()
    parts[4] = new_date

    inv[idx] = "|".join(parts)
    print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {code}!")


def remove_blood_bag(inv):
    code = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if not code:
        print("Mã túi máu không được để trống!")
        return

    idx = find_index(inv, code)

    if idx == -1:
        print(f"Lỗi: Không tìm thấy túi máu {code} trong kho!")
        return

    inv.pop(idx)
    print(f"Thành công: Đã xuất túi máu {code} khỏi kho!")


while True:
    print("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
""")

    choice = input("Chọn chức năng (1-5): ").strip()

    match choice:
        case "1":
            display_inventory(blood_inventory)
        case "2":
            add_blood_bag(blood_inventory)
        case "3":
            update_expiry(blood_inventory)
        case "4":
            remove_blood_bag(blood_inventory)
        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")