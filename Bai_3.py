raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa và in báo cáo")
    print("3. Tìm kiếm theo ID")
    print("4. Thoát")
    
    choose = input("Chọn chức năng: ")

    if choose == '1':
        print(raw_data)

    elif choose == '2' or choose == '3':
        find_id = ""
        if choose == '3':
            find_id = input("Nhập ID cần tìm: ").strip().upper()
        else:
            print(f"\nID| HỌ TÊN | SỐ ĐIỆN THOẠI | PHÒNG BAN")
            print("-" * 65)

        spilt_string = raw_data.split("|")
        
        found = False
        
        for emp in spilt_string:
            id_raw, name_raw, phone_raw, dept_raw = emp.split(";")

            id_nv = id_raw.strip().upper()
            name = name_raw.strip().title()
            dept = dept_raw.strip().upper()
            
            phone = phone_raw.strip().replace("-", "")
            if phone.isdigit():
                phone = "******" + phone[6:]
            else:
                phone = "Sai kiểu dữ liệu"

            if choose == '2':
                print(f"{id_nv} | {name} | {phone} | {dept}")
            
            elif choose == '3':
                if id_nv == find_id:
                    print("\n--- ĐÃ TÌM THẤY ---")
                    print(f"ID: {id_nv}\nTên: {name}\nSĐT: {phone}\nPhòng: {dept}")
                    found = True
                    break
        
        if choose == '3' and found == False:
            print("Không tìm thấy nhân viên này!")

    elif choose == '4':
        print("Thoát chương trình!")
        break