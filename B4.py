print("---- HEALTH CHECK SYSTEM ----")

age = int(input("Nhập tuổi bệnh nhân: "))
systolic_bp = int(input("Nhập huyết áp tâm thu (mmHg): "))
blood_sugar = int(input("Nhập đường huyết (mg/dL): "))

if age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    if age < 75 and 90 <= systolic_bp <= 140 and blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")

    
# (1) Phân tích & Đề xuất giải pháp

#   Input:
# - age (Tuổi, số nguyên): phải < 75
# - systolic_bp (Huyết áp tâm thu, số nguyên): phải nằm trong khoảng 90–140 mmHg
# - blood_sugar (Đường huyết, số nguyên): phải < 150 mg/dL

# Output:
# - Nếu dữ liệu hợp lệ và thỏa mãn tất cả điều kiện: In "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# - Nếu dữ liệu hợp lệ nhưng trượt bất kỳ điều kiện nào: In "TỪ CHỐI PHẪU THUẬT"
# - Nếu dữ liệu không hợp lệ (số âm, nhập sai kiểu): In "Dữ liệu nhập vào không hợp lệ"

# Giải pháp:
# Giải pháp 1 (Flat Logic):
# - Gộp tất cả điều kiện vào một câu lệnh if duy nhất.
# - Ưu điểm: ngắn gọn, dễ viết.
# - Nhược điểm: khó đọc khi có nhiều điều kiện, thông báo lỗi thường chung chung.

# Giải pháp 2 (Nested If):
# - Kiểm tra từng điều kiện theo thứ tự, lồng nhau.
# - Ưu điểm: dễ đọc, dễ mở rộng, có thể đưa thông báo lỗi chi tiết cho từng trường hợp.
# - Nhược điểm: code dài hơn, nhiều thụt lề.

#  Bảng so sánh:
# | Tiêu chí                  | Flat Logic           | Nested If                  |
# |---------------------------|----------------------|----------------------------|
# | Độ ngắn gọn               | Ngắn gọn             | Dài hơn                    |
# | Độ phức tạp khi đọc code  | Khó đọc khi dài      | Dễ đọc, rõ ràng            |
# | Trải nghiệm người dùng    | Thông báo chung chung| Thông báo chi tiết từng lỗi|

# Chốt lựa chọn:
# - Chọn Giải pháp 2 (Nested If) vì giá trị y khoa quan trọng: cần thông báo rõ ràng lý do từ chối.
# - Trade-off: code dài hơn nhưng dễ bảo trì, dễ hiểu cho nhân viên y tế.
