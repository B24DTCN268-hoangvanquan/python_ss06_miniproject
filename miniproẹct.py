laptop_stock = 0
phone_stock = 0
tablet_stock = 0
while True:
    print("\n===== MENU QUẢN LÝ KHO =====")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("5. Thoát")
    print("============================")

    menu_choice = input("Chọn chức năng: ")

    if menu_choice == "1":

        print("\n===== BÁO CÁO TỒN KHO =====")

        print(f"Laptop ({laptop_stock}): ", end="")
        for i in range(laptop_stock):
            print("*", end="")
        print()

        print(f"Phone ({phone_stock}): ", end="")
        for i in range(phone_stock):
            print("*", end="")
        print()

        print(f"Tablet ({tablet_stock}): ", end="")
        for i in range(tablet_stock):
            print("*", end="")
        print()

        print("===========================")

    elif menu_choice == "2":

        print("\n--- NHẬP KHO ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product_choice = input("Chọn sản phẩm: ")

        while True:
            quantity = int(input("Nhập số lượng: "))

            if quantity < 0:
                print("Số lượng không được âm. Vui lòng nhập lại!")
                continue
            else:
                break

        if product_choice == "1":
            laptop_stock += quantity
            print("Nhập Laptop thành công!")

        elif product_choice == "2":
            phone_stock += quantity
            print("Nhập Phone thành công!")

        elif product_choice == "3":
            tablet_stock += quantity
            print("Nhập Tablet thành công!")

        else:
            print("Sản phẩm không hợp lệ!")

    elif menu_choice == "3":

        print("\n--- XUẤT KHO ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product_choice = input("Chọn sản phẩm: ")

        while True:
            quantity = int(input("Nhập số lượng xuất: "))

            if quantity < 0:
                print("Số lượng không được âm. Vui lòng nhập lại!")
                continue
            else:
                break

        if product_choice == "1":

            if quantity > laptop_stock:
                print("Không đủ hàng!")
            else:
                laptop_stock -= quantity
                print("Xuất Laptop thành công!")

        elif product_choice == "2":

            if quantity > phone_stock:
                print("Không đủ hàng!")
            else:
                phone_stock -= quantity
                print("Xuất Phone thành công!")

        elif product_choice == "3":

            if quantity > tablet_stock:
                print("Không đủ hàng!")
            else:
                tablet_stock -= quantity
                print("Xuất Tablet thành công!")

        else:
            print("Sản phẩm không hợp lệ!")

    elif menu_choice == "4":

        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop_stock < 5:
            print("Laptop sắp hết hàng!")

        if phone_stock < 5:
            print("Phone sắp hết hàng!")

        if tablet_stock < 5:
            print("Tablet sắp hết hàng!")

        print("============================")

    elif menu_choice == "5":
        print("Thoát chương trình...")
        break

    else:
        print("Lựa chọn không hợp lệ!")