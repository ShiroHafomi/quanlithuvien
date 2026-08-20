from datetime import datetime

books = [
    {
        "id": 10,
        "title": "python",
        "author": "p",
        "year": 2000,
        "is_available": True
    }
]
users = [
    {
        "id": "1",
        "name": "phuoc"
    }
]

history = []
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
    print('=> [Thành công] Đã thêm sách "' + title + '" vào hệ thống với Mã ID: ' + str(book_id) + '.')
#xem sách
def hien_thi_danh_sach():
    print("\n--- DANH SÁCH SÁCH ---")

    if not books:
        print("=> [Thông báo] Danh sách sách đang trống.")
        return
    print("--------------------------------------------------------------------------------")
    print("ID | Tên sách | Tác giả | Năm xuất bản | Trạng thái")
    print("--------------------------------------------------------------------------------")
    for book in books:
        if book["is_available"]:
            trang_thai = "Sẵn sàng"
        else:
            trang_thai = "Đã mượn"
        print(book["id"], " ", book["title"], " ", book["author"], " ", book["year"], " ", trang_thai)
    print("--------------------------------------------------------------------------------")
    print("Tổng số:", len(books), "cuốn sách.")
    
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
        print("=> [Thông báo] Không tìm thấy cuốn sách nào phù hợp với từ khóa '" + tu_khoa + "'.")
        return

    print("[Kết quả tìm kiếm cho từ khóa '" + tu_khoa + "']:")

    for book in ket_qua:
        if book["is_available"]:
            trang_thai = "Sẵn sàng"
        else:
            trang_thai = "Đã mượn"
        print("- ID:" + str(book['id']) + " | Tên: " + book['title'] + " | " + "Tác giả:" + book['author'] + "  " + "Trạng thái:" + trang_thai)
        
#Quản lý đọc giả
def quan_ly_doc_gia():
    print("\n--- ĐĂNG KÝ THẺ ĐỘC GIẢ ---")
    user_id = input("Nhập Mã độc giả (ID số): ").strip()
    name = input("Nhập Tên độc giả: ").strip()
    if not user_id.isdigit():
        print("=> [Lỗi] Mã độc giả phải là số. Vui lòng nhập lại!")
        return
    for user in users:
        if user["id"] == user_id:
            print("=> [Lỗi] Mã độc giả " + user_id + " đã tồn tại trong hệ thống. Vui lòng thử lại!")
            return
    users.append(
        {
        "id": user_id,
        "name": name
        }
    )
    print("=> [Thành công] Độc giả " + name + " (ID: " + user_id + ") đã đăng ký thẻ thành công.")

#Mượn sách
def muon_sach():
    print("\n--- MƯỢN SÁCH ---")

    user_id = input("Nhập Mã độc giả (User ID): ").strip()
    book_id = input("Nhập Mã sách cần mượn (Book ID): ").strip()
    kiem_tra_user = None

    for user in users:
        if str(user["id"]) == user_id:
            kiem_tra_user = user
            break

    if kiem_tra_user is None:
        print("=> [Lỗi] Không tìm thấy độc giả có mã " + user_id + " trên hệ thống!")
        return

    kiem_tra_sach = None

    for book in books:
        if str(book["id"]) == book_id:
            kiem_tra_sach = book
            break

    if kiem_tra_sach is None:
        print("=> [Lỗi] Không tìm thấy sách có mã " + book_id + " trên hệ thống!")
        return

    if kiem_tra_sach["is_available"] == False:
        print("=> [Lỗi mượn sách] Sách "+ kiem_tra_sach["title"]+ " (ID: "+ str(kiem_tra_sach["id"])+ ") hiện đang được mượn.")
        return

    history.append({
        "user_id": user_id,
        "book_id": book_id,
        "action": "MƯỢN",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    kiem_tra_sach["is_available"] = False
    kiem_tra_sach["borrower_id"] = user_id
    print("=> [Thành công] Độc giả "+ kiem_tra_user["name"]+ " (ID: "+ user_id+ ") đã mượn sách "+ kiem_tra_sach["title"]+ " (ID: "+ str(kiem_tra_sach["id"])+ ") thành công.")
    


#Trả sách
def tra_sach():
    print("\n--- TRẢ SÁCH ---")

    book_id = input("Nhập Mã sách cần trả (Book ID): ").strip()

    kiem_tra_sach = None

    for book in books:
        if str(book["id"]) == book_id:
            kiem_tra_sach = book
            break

    if kiem_tra_sach is None:
        print("=> [Lỗi] Không tìm thấy sách có mã " + book_id)
        return

    if kiem_tra_sach["is_available"] == True:
        print("=> [Lỗi] Sách "+ kiem_tra_sach["title"]+ " (ID: "+ str(kiem_tra_sach["id"])+ ") hiện đang ở thư viện, không thể thực hiện thao tác trả!")
        return

    # Lưu lại người đang mượn trước khi xóa
    user_id = kiem_tra_sach["borrower_id"]

    # Cập nhật trạng thái sách
    kiem_tra_sach["is_available"] = True
    kiem_tra_sach["borrower_id"] = None

    # Lưu lịch sử
    history.append({
        "user_id": user_id,
        "book_id": book_id,
        "action": "TRẢ",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    print("=> [Thành công] Đã trả sách "+ kiem_tra_sach["title"]+ " (ID: "+ str(kiem_tra_sach["id"])+ ") về thư viện. Trạng thái hiện tại: Sẵn sàng.")
    
#Lịch sử giao dịch
def hien_thi_lich_su():
    print("\n--- LỊCH SỬ GIAO DỊCH ---")
    if not history:
        print("=> Chưa có giao dịch nào.")
        return
    print("----------------------------------------------------------------------------------")
    print("STT   MÃ ĐỘC GIẢ    MÃ SÁCH     HÀNH ĐỘNG      THỜI GIAN")
    print("----------------------------------------------------------------------------------")
    stt = 1

    for giao_dich in history:
        print("{:<6}{:<14}{:<12}{:<16}{:<20}".format(stt, giao_dich["user_id"], giao_dich["book_id"], giao_dich["action"], giao_dich["timestamp"]))
        stt += 1

    print("----------------------------------------------------------------------------------")
    print("Tổng số giao dịch:", len(history))

#Menu chính
def menu_chinh():
    """In menu chính của chương trình."""
    print("\n========================================")
    print("   HỆ THỐNG QUẢN LÝ THƯ VIỆN - V1.0")
    print("========================================")
    print("1. Thêm sách mới")
    print("2. Xem danh sách sách")
    print("3. Tìm kiếm sách")
    print("4. Đăng ký thẻ độc giả")
    print("5. Mượn sách")
    print("6. Trả sách")
    print("7. Xem lịch sử giao dịch")
    print("8. Thoát")
    print("----------------------------------------")

def main():
    """Điều khiển hoạt động chính của ứng dụng."""
    while True:
        menu_chinh()
        lua_chon = input("Vui lòng chọn chức năng (1-8): ").strip()

        if lua_chon == "1":
            them_sach_moi()
        elif lua_chon == "2":
            hien_thi_danh_sach()
        elif lua_chon == "3":
            tim_kiem_sach()
        elif lua_chon == "4":
            quan_ly_doc_gia()
        elif lua_chon == "5":
            muon_sach()
        elif lua_chon == "6":
            tra_sach()
        elif lua_chon == "7":
            hien_thi_lich_su()
        elif lua_chon == "8":
            print("Cảm ơn bạn đã sử dụng phần mềm Quản lý thư viện. Tạm biệt! \n[Chương trình kết thúc]")
            break
        else:
            print("=> [Lỗi] Lựa chọn '{lua_chon}' không hợp lệ. Vui lòng chỉ nhập từ 1 đến 8!")

if __name__ == "__main__":
    main()