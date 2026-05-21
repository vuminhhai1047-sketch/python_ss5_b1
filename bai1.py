


# Cách duyệt là duyệt từng tháng của chi nhanh , là khi chạy 1 tháng thì nó trình duyệt tháng đấy của tất cả chi nhánh
# Yêu cầu nghiệp vụ thì vòng lặp ngoài nên duyệt theo chi nhánh , vì nó duyệt 1 chi nhánh xong thì sẽ 1 chi nhánh ấy có bao nhiêu tháng của lương
# Nếu vòng ngoài mà duyệt theo tháng thì sai vì nó sẽ gom dữ liệu theo tháng chứ ko theo chi nhánh
# Vòng lặp trong nên duyệt theo tháng , bảo vì tác cụ muốn sắp xếp là duyệt theo chi nhanh của tổng thể thì nên sử dụng chi nhánh ở ngoài




branch_count = int(input('Nhập số lượng chi nhánh:'))
month_count = 3


for branch in range ( 1, branch_count + 1):
    for month in range(1,month_count + 1 ):
        revenue = int(input(f'Nhập doanh thu Chi nhánh {branch}, tháng {month}: '))
        print(f'Chi nhánh {branch} , tháng {month}: {revenue} triệu đồng')






