while True:
    so_luong = int(input("Nhập số lượng nhân viên: "))
    for i in range(so_luong):
        print(f"\nNhập thông tin nhân viên thứ {i + 1}")
        ten = input("Nhập tên nhân viên: ")
        ngay_lam = int(input("Nhập số ngày đi làm: "))
        print("\n--- Thông tin nhân viên ---")
        print("Tên nhân viên:", ten)
        print("Số ngày đi làm:", ngay_lam)

        if ngay_lam < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")
    tiep_tuc = input("\nBạn có muốn tiếp tục không? (y/n): ")

    if tiep_tuc == "n":
        print("Chương trình kết thúc!")
        break