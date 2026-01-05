# khởi tạo danh bạ
danh_ba = []


def hien_thi_danh_ba():
    print("\n---DANH SACH LIEN HE---")
    if danh_ba:
        for idx, contact in enumerate(danh_ba, start=1):
            print(f"{idx}. tên:  {contact['name']} - SĐT: {contact['phone']}")
    else:
        print("danh bạ trống")


def them_lien_he():
    print("\n---LIEN HE---")
    name = input('nhap ten e oi').strip()
    phone = input('nhap sdt e oi').strip()

    new_contact = {
        'name': name,
        'phone': phone
    }
    danh_ba.append(new_contact)
    print(f"✅ Đã thêm {name} vào danh bạ.")


def xoa_lien_he():
    print("\n---XOA LIEN HE---")
    name = input('nhap ten muon xoa e oi')
    global danh_ba
    # Lọc giữ lại những người KHÔNG có tên trùng với tên cần xóa
    danh_ba_moi = [c for c in danh_ba if c['name'] != name]
    if len(danh_ba_moi) < len(danh_ba):
        danh_ba = danh_ba_moi
        print(f"🗑️ Đã xóa {name}.")
    else:
        print("Không tìm thấy tên này để xóa.")

def sua_sdt():
    print("sua sdt: \n")
    name = input('nhap ten e oi')
    found = False
    for contact in danh_ba:
        if name in contact['name'].lower():
            sdt_moi = input('nhap sdt muon doi')
            contact['phone'] = sdt_moi
            found = True
    if not found:
        print("Không tìm thấy ai!")



def main():
    while True:
        print("\n=== QUẢN LÝ DANH BẠ (PYTHON DAY 1) ===")
        print("1. Xem danh bạ")
        print("2. Thêm liên hệ")
        print("3. Tìm kiếm")
        print("4. Xóa liên hệ")
        print("5. Sửa sđt")
        print("6. Thoát")

        choice = input("Mời chọn chức năng (1-5): ")

        if choice == '1':
            hien_thi_danh_ba()
        elif choice == '2':
            them_lien_he()
        elif choice == '4':
            xoa_lien_he()
        elif choice == '5':
            sua_sdt()
        elif choice == '6':
            print("Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")


if __name__ == '__main__':
    main()
