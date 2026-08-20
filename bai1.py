books = []
#Thêm sách mới
def them_sach_moi():
    """Nhập thông tin và thêm một cuốn sách mới vào danh sách."""
    print("\n--- THÊM SÁCH MỚI ---")

    title = input("Nhập tên sách: ").strip()
    author = input("Nhập tên tác giả: ").strip()

    # Yêu cầu nhập lại nếu năm xuất bản không phải là số.
    while True:
        year = input("Nhập năm xuất bản: ").strip()
        if year.isdigit():
            year = int(year)
            break
        print("=> [Lỗi] Năm xuất bản phải là một số. Vui lòng nhập lại!")
    book_id = len(books) + 1

    books.append(
        {
            "id": book_id,
            "title": title,
            "author": author,
            "year": year,
            "is_available": True,
        }
    )
    print(
        f'=> [Thành công] Đã thêm sách "{title}" '
        f"vào hệ thống với Mã ID: {book_id}."
    )
#xem sách
def hien_thi_danh_sach():
    """Hiển thị tất cả sách dưới dạng bảng đơn giản."""
    print("\n--- DANH SÁCH SÁCH ---")

    if not books:
        print("=> [Thông báo] Danh sách sách đang trống.")
        return
    duong = "-" * 96
    print(duong)
    print(
    f"{'ID':<5}"
        f"{'Tên sách':<32}"
        f"{'Tác giả':<25}"
        f"{'Năm xuất bản':<10}"
        f"{'Trạng thái':<15}"
    )
    print(duong)
    for book in books:
        if book["is_available"]:
            trang_thai = "Sẵn sàng"
        else:
            trang_thai = "Đã mượn"
        print(
            f"{book['id']:<5}"
            f"{book['title']:<32}"
            f"{book['author']:<25}"
            f"{book['year']:<10}"
            f"{trang_thai:<15}"
        )
    print(duong)
    print(f"Tổng số: {len(books)} cuốn sách.")
#Tìm kiếm sách
def tim_kiem_sach():
    """Tìm sách theo một phần tên sách hoặc tên tác giả."""
    print("\n--- TÌM KIẾM SÁCH ---")
    tu_khoa = input("Nhập từ khóa (tên sách hoặc tác giả): ").strip()

    if not tu_khoa:
        print("=> [Lỗi] Từ khóa không được để trống!")
        return
    tu_khoa_thuong = tu_khoa.lower()
    ket_qua = []
    for book in books:
        title_thuong = book["title"].lower()
        author_thuong = book["author"].lower()
        if tu_khoa_thuong in title_thuong or tu_khoa_thuong in author_thuong:
            ket_qua.append(book)
    if not ket_qua:
        print(
            "=> [Thông báo] Không tìm thấy cuốn sách nào "
            f"phù hợp với từ khóa '{tu_khoa}'."
        )
        return

    print(f"[Kết quả tìm kiếm cho từ khóa '{tu_khoa}']:")

    for book in ket_qua:
        if book["is_available"]:
            trang_thai = "Sẵn sàng"
        else:
            trang_thai = "Đã mượn"
        print(
            f"- ID: {book['id']} | Tên: {book['title']} | "
            f"Tác giả: {book['author']} | Trạng thái: {trang_thai}"
        )
#Menu chính
def menu_chinh():
    """In menu chính của chương trình."""
    print("\n========================================")
    print("   HỆ THỐNG QUẢN LÝ THƯ VIỆN - V1.0")
    print("========================================")
    print("1. Thêm sách mới")
    print("2. Xem danh sách sách")
    print("3. Tìm kiếm sách")
    print("4. Thoát")
    print("----------------------------------------")

def main():
    """Điều khiển hoạt động chính của ứng dụng."""
    while True:
        menu_chinh()
        lua_chon = input("Vui lòng chọn chức năng (1-4): ").strip()

        if lua_chon == "1":
            them_sach_moi()
        elif lua_chon == "2":
            hien_thi_danh_sach()
        elif lua_chon == "3":
            tim_kiem_sach()
        elif lua_chon == "4":
            print("Cảm ơn bạn đã sử dụng phần mềm Quản lý thư viện. Tạm biệt! \n[Chương trình kết thúc]")
            break
        else:
            print(
                f"=> [Lỗi] Lựa chọn '{lua_chon}' không hợp lệ. "
                "Vui lòng chỉ nhập từ 1 đến 4!"
            )

if __name__ == "__main__":
    main()