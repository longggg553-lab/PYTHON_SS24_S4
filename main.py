class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

while True:
    print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        print("\n--- DANH SÁCH ĐỒ UỐNG ---")
        print("Mã món | Tên món | Giá bán | Trạng thái")
        for drink in menu:
            if drink.is_available:
                status = "Đang bán"
            else:
                status = "Ngừng bán"
            print(drink.code, "|", drink.name, "|", drink.price, "|", status)

    elif choice == "2":
        code = input("Nhập mã món: ").upper()
        check = False

        for drink in menu:
            if drink.code == code:
                check = True

        if check:
            print("Mã món đã tồn tại trong hệ thống!")
        else:
            name = input("Nhập tên món: ")
            price = int(input("Nhập giá bán: "))

            if price <= 0:
                print("Giá bán không hợp lệ!")
            else:
                menu.append(Drink(code, name, price))
                print("Thành công: Đã thêm món", name, "vào thực đơn!")

    elif choice == "3":
        code = input("Nhập mã món cần cập nhật: ").upper()
        found = False

        for drink in menu:
            if drink.code == code:
                drink.toggle_available()
                found = True

                if drink.is_available:
                    print("Trạng thái hiện tại: Đang bán")
                else:
                    print("Trạng thái hiện tại: Ngừng bán")

        if found == False:
            print("Không tìm thấy món có mã này!")

    elif choice == "4":
        print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
        break

    else:
        print("Lựa chọn không hợp lệ!")