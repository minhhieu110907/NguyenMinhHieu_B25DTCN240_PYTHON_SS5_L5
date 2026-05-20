while True:
    choice = int(input(f"""
----- MENU -----
1. Nhập dữ liệu và xem báo cáo thông kẻ
2. Xem hướng dẫn sử dụng
3. Thoát chương trình
Mời bạn nhập vào lựa chọn: 
"""))
    if choice == 1:
        count = 0
        student = []
        branch_totals = []

        while True:
            numbers_of_branch = int(input("Nhập vào số lượng chi nhánh: "))
            if numbers_of_branch <= 0:
                print("Số lượng chi nhánh phải lớn hơn 0. Vui lòng nhập lại!")
            else:
                break

        while True:
            numbers_of_classroom = int(
                input("Nhập vào số lớp học trong mỗi chi nhánh: ")
            )
            if numbers_of_classroom <= 0:
                print("Số lượng lớp học phải lớn hơn 0. Vui lòng nhập lại!")
            else:
                break
        
        max_value = 0
        max_branch = 0

        for i in range(numbers_of_branch):

            total_students = 0
            print(f"Chi nhánh {i + 1}:")

            for j in range(numbers_of_classroom):

                while True:
                    numbers_of_student = int(
                        input(f"Nhập vào số lượng học viên lớp {j+1} - Nhánh {i+1}: ")
                    )

                    if numbers_of_student < 0:
                        print("Số lượng học sinh phải lớn hơn 0. Vui lòng nhập lại!")
                    else:
                        total_students += numbers_of_student

                        if numbers_of_student < 10:
                            student.append(f"Lớp {j+1} - Chi nhánh {i+1}: {numbers_of_student} học viên")

                        if numbers_of_student > 10:
                            count += 1

                        break

            branch_totals.append(total_students)

            if i == 0:
                max_value = total_students
            else:
                if total_students > max_value:
                    max_value = total_students
                    max_branch = i + 1

        for i in range(len(branch_totals)):
            print(
                f"Tổng số học viên chi nhánh {i+1}: "
                f"{branch_totals[i]}"
        )

        print(
            f"\nChi nhánh có tổng số học viên cao nhất: "
            f"Chi nhánh {max_branch} ({max_value} học viên)"
    )

    print("\nDanh sách các lớp có sĩ số dưới 10 học viên:")

    if len(student) == 0:
        print("Không có lớp nào dưới 10 học viên")

    else:
        for s in student:
            print(s)

    if count == (numbers_of_branch * numbers_of_classroom):
        print("\nThông báo: Toàn bộ các lớp đều trên 10 học viên")

    elif choice == 2:
        print(f"""
--- HƯỚNG DẪN SỬ DỤNG HỆ THỐNG ---
Hệ thống cho phép người dùng nhập:

Số lượng chi nhánh
Số lớp học của từng chi nhánh
Số học viên của từng lớp
Chương trình sẽ xử lý dữ liệu trực tiếp trong quá trình nhập dữ liệu.

Với mỗi chi nhánh, hệ thống cần hiển thị

Tổng số học viên của từng chi nhánh
Chi nhánh có tổng số học viên cao nhất
Danh sách các lớp có sĩ số dưới 10 học viên
Thông báo nếu không có lớp nào dưới 10 học viên
""")


    elif choice == 3:
        print("Cảm ơn bạn đã sử dụng chương trình!")
        break

    if choice not in [1, 2, 3]:
        print("Lựa chọn không hợp lệ")
        continue