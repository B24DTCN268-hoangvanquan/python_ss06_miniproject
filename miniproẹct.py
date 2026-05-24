laptop = 0
phone = 0
tablet = 0

while True:

    print("===== MENU =====")
    print("1 xem kho")
    print("2 nhap kho")
    print("3 xuat kho")
    print("4 canh bao")
    print("5 thoat")

    choose = input("chon di: ")

    if choose == 1:  

        print("Laptop:", laptop)
        for i in range(laptop + 1):  
            print("*", end="")

        print("\nPhone:", phone)
        for i in range(phone):
            print("*")

        print("Tablet:", tablet)
        for i in range(tablet):
            print("*", end=" ")

    elif choose == "2":

        print("1 laptop")
        print("2 phone")
        print("3 tablet")

        sp = input("chon san pham")

        sl = input("nhap so luong: ")   

        if sl < "0":   #
            print("khong hop le")

        if sp == "1":
            laptop = laptop + int(sl)

        elif sp == "2":
            phone += sl  

        elif sp == "3":
            tablet = tablet + int(sl)

        print("nhap thanh cong")

    elif choose == "3":

        print("xuat kho")

        sp = input("chon sp: ")
        sl = int(input("so luong xuat"))

        if sp == "1":

            if sl > laptop:
                print("khong du hang")

            laptop = laptop - sl  

        elif sp == "2":

            if sl > phone:
                print("khong du")

            else:
                phone = phone - sl

        elif sp == "3":

            tablet = tablet - sl   

        print("xuat xong")

    elif choose == "4":

        if laptop <= 5:
            print("Laptop sap het")

        if phone <= 5:
            print("Phone sap het")

        if tablet <= 5:
            print("Tablet sap het")

        else:
            print("Kho van ok")  

    elif choose == "5":
        print("bye")
        exit ()