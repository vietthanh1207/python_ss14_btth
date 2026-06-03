danh_sach_hoc_sinh = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def hien_thi_bang_diem(book):
    if len(book) == 0:
        print("Danh sách học sinh đang trống!")
        return

    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên Học Sinh | Điểm Toán | Điểm Anh | ĐTB")

    for hoc_sinh in book:
        diem_toan = hoc_sinh["info"][0]
        diem_anh = hoc_sinh["info"][1]
        diem_trung_binh = (diem_toan + diem_anh) / 2

        print(
            f"{hoc_sinh['id']} | "
            f"{hoc_sinh['name']} | "
            f"{diem_toan} | "
            f"{diem_anh} | "
            f"{diem_trung_binh:.2f}"
        )


def them_hoc_sinh(book):

    while True:
        ma_hoc_sinh = input(
            "Nhập mã học sinh mới: "
        ).strip().upper()

        trung_ma = False

        for hoc_sinh in book:
            if hoc_sinh["id"] == ma_hoc_sinh:
                trung_ma = True
                break

        if trung_ma:
            print(
                f"Lỗi: Mã học sinh {ma_hoc_sinh} đã tồn tại!"
            )
        else:
            break

    ten_hoc_sinh = input(
        "Nhập tên học sinh: "
    ).strip().title()

    diem_toan = float(
        input("Nhập điểm Toán: ")
    )

    diem_anh = float(
        input("Nhập điểm Anh: ")
    )

    hoc_sinh_moi = {
        "id": ma_hoc_sinh,
        "name": ten_hoc_sinh,
        "info": (diem_toan, diem_anh)
    }

    book.append(hoc_sinh_moi)

    print(
        f"Thành công: Đã thêm học sinh "
        f"{ma_hoc_sinh} vào hệ thống!"
    )


def cap_nhat_diem(book):

    ma_hoc_sinh = input(
        "Nhập mã học sinh cần cập nhật: "
    ).strip().upper()

    for hoc_sinh in book:

        if hoc_sinh["id"] == ma_hoc_sinh:

            diem_toan_moi = float(
                input("Nhập điểm Toán mới: ")
            )

            diem_anh_moi = float(
                input("Nhập điểm Anh mới: ")
            )

            # Ghi đè tuple mới
            hoc_sinh["info"] = (
                diem_toan_moi,
                diem_anh_moi
            )

            print(
                f"Thành công: Đã cập nhật điểm "
                f"cho học sinh {ma_hoc_sinh}!"
            )

            return

    print("Không tìm thấy học sinh!")


def xoa_hoc_sinh(book):

    ma_hoc_sinh = input(
        "Nhập mã học sinh cần xóa: "
    ).strip().upper()

    for hoc_sinh in book:

        if hoc_sinh["id"] == ma_hoc_sinh:

            book.remove(hoc_sinh)

            print(
                f"Thành công: Đã xóa hồ sơ "
                f"học sinh {ma_hoc_sinh} "
                f"khỏi hệ thống!"
            )

            return

    print("Không tìm thấy học sinh!")


def hien_thi_menu():

    print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
    print("1. Xem bảng điểm học sinh")
    print("2. Thêm hồ sơ học sinh mới")
    print("3. Cập nhật điểm số")
    print("4. Xóa hồ sơ học sinh")
    print("5. Thoát chương trình")
    print("================================")


def main():

    while True:

        hien_thi_menu()

        lua_chon = input(
            "Chọn chức năng (1-5): "
        )

        if lua_chon == "1":
            hien_thi_bang_diem(
                danh_sach_hoc_sinh
            )

        elif lua_chon == "2":
            them_hoc_sinh(
                danh_sach_hoc_sinh
            )

        elif lua_chon == "3":
            cap_nhat_diem(
                danh_sach_hoc_sinh
            )

        elif lua_chon == "4":
            xoa_hoc_sinh(
                danh_sach_hoc_sinh
            )

        elif lua_chon == "5":
            print(
                "Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ!"
            )


main()