#Câu 2
flag = 0
password = 123456

for i in range(3):
    enter_pass = int(input("Nhập vào mật khẩu của bạn:"))
    if (enter_pass == password):
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai, vui lòng nhập lại")

    if (flag == 0):
        print("Tài khoản đã bị khóa!")