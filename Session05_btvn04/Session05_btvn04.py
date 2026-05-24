'''
- Input: 
branch (int) : lấy số lượng chi nhánh
students (int) : số học viên 
- output:
in ra chi nhánh, lớp và trạng thái (str)
- các bước làm bài:
B1: nhập dữ liệu liên tục (while True)
B2: nhập số lượng chi nhánh
for chuyền vào số lượng chi nhánh
B3: nhập số học viên
B4: check điều kiện:
    Nếu có 0 học viên đi học → lớp vắng toàn bộ, bỏ qua đánh giá trạng thái
    Nếu có từ 20 học viên đi học trở lên → lớp học ổn định
    Nếu có dưới 20 học viên đi học → lớp cần được nhắc nhở theo dõi
B5: in ra kết quả và thoát vòng lặp 
B6: nhập xong hết thoát vòng lặp - kết thúc
'''

while True:
    branch = int(input("Nhập số lượng chi nhánh: "))
    for i in range(branch):
        print(f"Chi nhánh {i + 1}")
        for j in range(2):
            while True: 
                students = int(input(f"Nhập số học viên đi học của lớp {j + 1}:"))
                if students < 0:
                    print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                else:
                    if students == 0:
                        status = (" lớp vắng toàn bộ, bỏ qua đánh giá trạng thái")
                        print("lớp vắng toàn bộ, bỏ qua đánh giá trạng thái")
                        break
                    elif students >= 20:
                        status = " lớp học ổn định"
                        print(f"Chi nhánh {i + 1} - Lớp {j + 1}: {status}")
                        break
                    else:
                        status = "lớp cần được nhắc nhở theo dõi" 
                        print(f"Chi nhánh {i + 1} - Lớp {j + 1}: {status}")
                        break
    break   

