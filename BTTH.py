employee_count = int(input("Nhập số lượng nhân viên: "))
for employee in range(1, employee_count + 1):
    print(f"\n===== Nhân viên {employee} =====")
    employee_name = input("Nhập tên nhân viên: ")
    work_days = int(input("Nhập số ngày làm việc: "))
    if work_days < 0 or work_days > 22:
        print("Dữ liệu không hợp lệ")
        continue
    print(f"\nTên nhân viên: {employee_name}")
    print(f"Số ngày làm việc: {work_days}")
    if work_days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
    print("\nBiểu đồ ngày làm:")

    for row in range(1):

        for star in range(work_days):
            print("*", end="")

    print()
    if work_days >= 18:
        print("Đánh giá: Làm việc chăm chỉ")

    elif work_days < 10:
        print("Đánh giá: Làm việc ít")

    else:
        print("Đánh giá: Làm việc bình thường")