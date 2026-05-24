'''
1. Phân tích lỗi
    1.1. Dò luồng thực thi trace code với các test case sau:
        chi nhánh 1: total_student = 0 -> 0 + 30 = 30
                                          30 + 25 = 55
                                          55 + 28 = 83
        chi nhánh 2: total_student = 83 -> 83 + 20 = 103
                                           103 + 22 = 125
                                           125 + 18 = 143
            Sai vì hệ thống cộng dồn thêm 83 của chi nhánh 1
        chi nhánh 3: total_student = 143 ->  143 + 35 = 178
                                             178 + 32 = 210
                                             210 + 30 = 240
            Sai vì hệ thống tiếp tục cộng dồn dữ liệu các chi nhánh trước
'''
# 2. Sửa code
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")

    total_students = 0

    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")