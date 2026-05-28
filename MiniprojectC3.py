total_product = 0
total_contain = 0

for i in range(1, total_product + 1):
    total = int(input("Nhập số lượng sản phẩm của thùng (nhập 0 để kết thúc): "))
    
    if total < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif total == 0:
        break 
    else:
        total_product += total
        total_contain += 1

print("\nKết quả thống kê")
print(f"Tổng số thùng hàng hợp lệ đã đếm: {total_contain}")
print(f"Tổng số lượng sản phẩm thu được: {total_product}")
