Patient_name = input("Nhập tên bệnh nhân: ")
birthday = int(input("Nhập năm sinh: "))
sick_day = int(input("Nhập số ngày bị bệnh: "))
temperture_body = float(input("Nhập nhiệt độ cơ thể: "))
cost = float(input("Nhập chi phí khám: "))

current_year = 2026

if Patient_name == "":
    print("Tên không được để trống")
    exit()

if birthday < 1900 or birthday > current_year:
    print("Năm sinh không thoả mãn")
    exit()

if sick_day < 0:
    print("Số ngày bị bệnh không được âm")
    exit()

if temperture_body < 30 or temperture_body > 45:
    print("Nhiệt độ cơ thể không thoả mãn")
    exit()

if cost <= 0:
    print("Chi phí khám không thoả mãn")
    exit()

# Tính tuổi
age_Patient = current_year - birthday

fee = cost * 0.1
total = cost + fee

if temperture_body > 38 and sick_day > 3:
    status = "Nguy hiểm"
elif temperture_body > 38:
    status = "Sốt cao"
elif temperture_body > 37.5:
    status = "Sốt nhẹ"
else:
    status = "Bình thường"
if status == "Nguy hiểm":
    if age_Patient > 60:
        Priority = "Cấp cứu"
    else:
        Priority = "Ưu tiên cao"
else:
    Priority = "Bình thường"

rating_cost = "Cao" if total > 500000 else "Thấp"

print("--- KẾT QUẢ ---")
print(f"Tên: {Patient_name}")
print(f"Tuổi: {age_Patient}")
print(f"Nhiệt độ: {temperture_body}")
print(f"Số ngày bệnh: {sick_day}")
print(f"Tình trạng: {status}")
print(f"Mức độ ưu tiên: {Priority}")
print(f"Tổng chi phí: {total}")
print(f"Mức chi phí: {rating_cost}")