# 1 Phân tích và thiết kế giải pháp
# Input
# Người dùng nhập:
# Mã nhân viên
# Họ và tên
# Phòng ban

# Output
# Hợp lệ:
# In Phiếu Hồ sơ Nhân sự.
# Không hợp lệ:
# Nếu mã nhân viên hoặc họ tên rỗng / chỉ chứa khoảng trắng:
# Mã nhân viên hoặc Họ tên không hợp lệ!

# Giải pháp
# Dùng vòng lặp for để nhập đúng 3 nhân viên.
# Dùng .strip() để kiểm tra dữ liệu rỗng hoặc khoảng trắng.
# Nếu hợp lệ → in hồ sơ.
# Nếu không hợp lệ → báo lỗi.

# Pseudocode
# Lặp 3 lần:
#     Nhập mã nhân viên
#     Nhập họ tên
#     Nhập phòng ban

#     Nếu mã hoặc họ tên rỗng:
#         Báo lỗi
#     Ngược lại:
#         In hồ sơ nhân sự

# Kết thúc chương trình

# 2 code
print("===== HỆ THỐNG KHỞI TẠO HỒ SƠ NHÂN SỰ =====")

for employee_number in range(1, 4):

    print(f"\n----- Nhập thông tin nhân viên thứ {employee_number} -----")

    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")

    if employee_id == "" or full_name == "":
        print("[ERROR] Mã nhân viên hoặc Họ tên không hợp lệ!")
    else:
        print("\n========== HỒ SƠ NHÂN SỰ ==========")
        print("Mã nhân viên :", employee_id)
        print("Họ và tên    :", full_name)
        print("Phòng ban    :", department)
        print("===================================")

print("\nĐã hoàn tất khởi tạo hồ sơ cho 3 nhân viên!")