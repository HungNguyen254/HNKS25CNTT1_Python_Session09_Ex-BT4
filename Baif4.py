order_list = [
"GE001 - PENDING",
"GE002 - DELIVERING",
"GE003 - CANCELLED"
]
while True:
    print('Hệ thống quản lý đơn hàng GRAB EXPRESS')
    print('1.Hiển thị danh sách đơn hàng')
    print('2.Cập nhật danh sách đơn hàng')
    print('3.Thống kê đơn hàng theo trạng thái')
    print('4.Thoát chương trình')
    Choose = int(input('Nhập lựa chọn của bạn: '))
    match Choose:
        case 1:
            print(order_list)
        case 2:
            while True:
                print('===Cập nhật danh sách đơn hàng===')
                print('1.Thêm đơn hàng mới')
                print('2.Sửa đơn hàng theo vị trí')
                print('3.Xóa đơn hàng theo vị trí')
                print('4.Quay lại menu chính')
                Choose_edit = int(input('Nhập lựa chọn của bạn'))
                match Choose_edit:
                    case 1:
                        Add_order = input('Nhập mã đơn hàng mới: ').upper()
                        status_new_order = input(f'Nhập trạng thái đơn hàng {Add_order}: ').upper()
                        New_order  = Add_order.strip() +"-".strip()+ status_new_order.strip()
                        order_list.append(New_order)
                    case 2:
                        Edit_by_index = int(input('Nhập vị trí của đơn hàng: '))
                        for index,name in enumerate(order_list):
                            if Edit_by_index == index:
                                Order_after_edit = input('Nhập mã đơn hàng mới: ').upper()
                                Order_status_after_edit = input('Nhập trạng thái mới: ').upper()
                                New_order_after_edit = Order_after_edit.strip() + '-'.strip()+Order_status_after_edit.strip()
                                order_list[Edit_by_index] = New_order_after_edit
                            else:
                                print('Không tìm thấy mã đơn hàng')
                    case 3:
                        Delete_order_by_index = int(input('Nhập vị trí đơn hàng muốn xóa: '))
                        for index,name in enumerate(order_list):
                            if index == Delete_order_by_index:
                                order_list.pop(Delete_order_by_index)
                                print('đã xóa đơn hàng thành công')
                    case 4:
                        break
        case 3:
            Group_order_by_status = []
            status_want_group = input('Nhập trạng thái bạn muốn thống kê: ').upper()
            for i in order_list:
                if status_want_group in i:
                    Group_order_by_status.append(i)
            print(Group_order_by_status)
        case 4:
            break