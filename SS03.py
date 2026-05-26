# phân tích luồng chạy: 
# input: họ tên bệnh nhân: (str), tuổi của bệnh nhân: (int)
# đề xuất giải pháp: 
# Sau khi nhận dữ liệu, hệ thống phải áp dụng Cấu trúc điều kiện (if-elif-else) để xử lý quy tắc phân luồng tự động như sau:
# Nếu bệnh nhân dưới 6 tuổi: Xếp loại "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
# Nếu bệnh nhân từ 80 tuổi trở lên: Xếp loại "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
# Các trường hợp còn lại (từ 6 đến 79 tuổi): Xếp loại "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
#   Pseudocode:
#       Nhập tên
#       Nhập tuổi

#       Nếu tên rỗng hoặc chỉ toàn khoảng trắng:
#          In "LỖI: Tên không hợp lệ..."
#           Kết thúc
#
#       Nếu tuổi < 0 hoặc tuổi > 150:
#           In "LỖI: Tuổi nằm ngoài phạm vi..."
#           Kết thúc
#       Nếu tuổi < 6:
#            Phân loại = "ƯU TIÊN: Bệnh nhi..."
#       Ngược lại nếu tuổi >= 80:
#           Phân loại = "ƯU TIÊN: Người cao tuổi..."
#       Ngược lại:
#           Phân loại = "KHÁM THƯỜNG..."
#       In Phiếu khám bệnh: Tên, Tuổi, Phân loại

# phần 2: triển khai code

patient_name = input("Nhập tên bệnh nhân vào: ")
patient_age = int(input("Nhập tuổi bệnh nhân vào: "))

if patient_name == "":
    print("LỖI: Tên, tuổi không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

if patient_age == "":
    print("LỖI: Tên, tuổi không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

if patient_age < 0 or patient_age > 100:
    print("LỖI: Tên, tuổi không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

if patient_age < 6:
    classed = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif patient_age > 80:
    classed = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else :
    classed = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

print("\n---- PHIẾU KHÁM BỆNH ĐIỆN TỬ ----")
print(f"Họ và tên: {patient_name}")
print(f"Tuổi: {patient_age}")
print(f"Kết quả phân luồng: {classed}")

