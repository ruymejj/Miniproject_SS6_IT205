#Câu 1
price = int(input("Nhập vào đơn giá sản phẩm: "))
stock = int(input("Nhập vào số lượng sản phẩm: "))

total_price = 0
total_price = price * stock

if total_price >= 1000000:
    total_price = total_price - (total_price * 0.1)
else:
    print("Không được giảm giá!")
print(f"Tổng số tiền thanh toán là {total_price}")