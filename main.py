"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import make_orders, money, format_order, total_cod, find_order, add_order, count_by_district


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: in danh sách có số thứ tự và dòng tổng; danh sách rỗng in "Danh sách đơn đang trống."."""
    if len(orders) == 0:
        print("Danh sách đơn đang trống.")
    else:
        for i in range(len(orders)):
            print(f"{i + 1}. {format_order(orders[i])}")

        count, total = total_cod(orders)
        print(f"Tổng: {count} đơn, thu hộ {money(total)}")


def add_menu(orders):
    """Chức năng 2: hỏi mã, người nhận, quận, tiền thu hộ; in kết quả hoặc "Lỗi: <thông báo>"."""
    code = input("Nhập mã vận đơn:")
    name = input("Nhập tên người nhận:")
    district = input("Nhập Quận:")
    cod = input("Nhập số tiền cần thu hộ:")
    try:
        order = add_order(orders,code,name,district,cod)
        print(f"Đã thêm đơn: {format_order(order)}")
    except ValueError:
        print("Dữ liệu nhập vào khoogn hợp lêj")
    


def find_menu(orders):
    """Chức năng 3: hỏi mã đơn, in đơn tìm thấy hoặc thông báo không tìm thấy, kèm số mã đã so sánh."""
    code = input("Nhập mã đơn cần tìm:")
    found,count=find_order(orders,code)
    if found is None:
        print(f"Không tìm thấy đơn hàng (đã so sánh {count} mã).")
    else:
        print(f"Tìm thấy: {format_order(found)} (đã so sánh {count} mã).")

 
def district_menu(orders):
    """Chức năng 4: hỏi tên quận, in số đơn; tên trống in "Lỗi: Quận không được để trống"."""
    district = input("Nhập Quận:")
    if district.strip() == "":
        print("Lỗi: Quận không được để trống")
    else:
        count = count_by_district(orders, district)
        print(f"Số đơn tại quận {district.strip()}: {count}")



def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Nhập chức năng:")
        match choice:
            case "1":
                show_orders(orders)
            case "2":
                add_menu(orders)
            case "3":
                find_menu(orders)
            case "4":
                district_menu(orders)
            case "5":
                print("Đã lưu ca làm việc. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")


if __name__ == "__main__":
    main()