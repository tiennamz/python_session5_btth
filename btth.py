num_of_employee = int(input("Nhập vào số nhân viên: "))
for employee in range(1, num_of_employee + 1):
    name = input("Nhập tên nhân viên: ")
    date = int(input("Nhập số ngày làm việc: "))
    if date < 0 or date > 22:
        print("Ngày làm việc không hợp lệ")
        continue
    
    print(f"{name}:", end =" ")
    
    for i in range(date):
        print("*", end ="")
    print()


    if date >= 18:
        print("Làm việc chăm chỉ")
    elif date < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")





