from datetime import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def display_records(records):
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN ---")

    for i in range(len(records)):
        data = records[i].split("-")

        print(
            f"{i + 1}. [{data[0]}] "
            f"{data[1]} | "
            f"Năm sinh: {data[2]} | "
            f"Chẩn đoán: {data[3]}"
        )
        
def add_patient(records):
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    for record in records:
        if record.startswith(patient_id):
            print("\nMã bệnh nhân đã tồn tại!")
            return

    name = input("Nhập tên bệnh nhân: ").strip()
    name = name.replace("-", " ").title()

    current_year = datetime.now().year

    while True:
        birth_year = input("Nhập năm sinh: ").strip()

        if birth_year.isdigit():
            birth_year = int(birth_year)

            if 1900 <= birth_year <= current_year:
                break

        print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán: ").strip()
    diagnosis = diagnosis.replace("-", " ").capitalize()

    new_record = "-".join([
        patient_id,
        name,
        str(birth_year),
        diagnosis
    ])

    records.append(new_record)

    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu được lưu là:")
    print(new_record)


def update_diagnosis(records):
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    for i in range(len(records)):
        data = records[i].split("-")

        if data[0] == patient_id:
            print(f"\nTìm thấy bệnh nhân: {data[1]}")
            print(f"Chẩn đoán hiện tại: {data[3]}")

            new_diagnosis = input("Nhập chẩn đoán mới: ").strip()
            new_diagnosis = new_diagnosis.replace("-", " ").capitalize()

            data[3] = new_diagnosis

            records[i] = "-".join(data)

            print("\nCập nhật chẩn đoán thành công!")
            print("Dữ liệu mới được lưu:")
            print(records[i])
            return

    print(f"\nKhông tìm thấy bệnh nhân mang mã {patient_id}!")


def generate_age_report(records):
    current_year = datetime.now().year

    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0

    for record in records:
        data = record.split("-")

        age = current_year - int(data[2])

        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1

    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")


while True:
    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
==================================================
""")

    choice = input("Chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
        continue
    
    match choice:
        case 1:
            display_records(patient_records)
        case 2:
            add_patient(patient_records)
        case 3:
            update_diagnosis(patient_records)
        case 4:
            generate_age_report(patient_records)
        case 5:
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")