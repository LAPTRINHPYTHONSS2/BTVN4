# Nhập dữ liệu
ho_ten = input("Nhập họ và tên bệnh nhân: ")
tuoi_str = input("Nhập tuổi: ")

# Bẫy lỗi: Kiểm tra tên trống
if not ho_ten.strip():
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

# Bẫy lỗi: Kiểm tra tuổi là số và phạm vi hợp lệ
try:
    tuoi = int(tuoi_str)
    if tuoi < 0 or tuoi > 150:
        raise ValueError
except ValueError:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

# Phân luồng ưu tiên
if tuoi < 6:
    ket_qua = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif tuoi >= 80:
    ket_qua = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else:
    ket_qua = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

# In phiếu khám
print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print(f"Họ tên: {ho_ten.strip()}")
print(f"Tuổi: {tuoi}")
print(f"Kết quả: {ket_qua}")