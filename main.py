"""
    inventory = [{"id": ad,"name": a,"price": 123,"stock": 5,"minimum_stock": 5,"total_price": 123456,"status": canh bao}]
"""

def caculate_ingredients(price,stock,minimum_stock):
    total_price = price*stock
    status = ""
    if stock == 0:
        status = "Hết hàng"
    elif stock < minimum_stock:
        status = "Cảnh báo (Cần nhập hàng)"
    elif stock >= minimum_stock and stock <= (minimum_stock*3):
        status = "An toàn"
    else:
        status = "Quá tải (Thặng dư)"
    
    return total_price,status



def show_inventory(list_item):
    if list_item:
        print("DANH SÁCH SẢN PHẨM")
        print(f"{'Mã SP':<8}| {'Tên SP':<8}| {'Đơn giá':<14}| {'Số lượng tồn kho':<17} | {'Tồn kho tối thiểu':<18} | {'Tổng giá trị tồn kho':<20} | {'Trạng thái tồn kho'}")
        for item in list_item:
            print(f"{item["id"]:<8}| {item["name"]:<8}| {item["price"]:<14}| {item["stock"]:<17} | {item["minimum_stock"]:<18} | {item["total_price"]:<20} | {item["status"]}")
    else:
        print("Chưa có sản phẩm nào trong kho hàng!")

def add_product(list_item):
    while True:
        id = input("Nhập vào mã sản phẩm: ")
        if id:
            break
        else:
            print("Mã SP không được để trống!")
    
    while True:
        name = input("Nhập vào tên sản phẩm: ")
        if name:
            break
        else:
            print("Tên SP không được để trống!")

    while True:
        try:
            price = int(input("Nhập vào giá sản phẩm: "))
            if price<0:
                raise ValueError(print("Giá trị sản phẩm phải lớn hơn 0"))
            break
        except ValueError:
            print("Vui lòng nhập số")

    while True:
        try:
            stock = int(input("Nhập vào số lượng sản phẩm tồn kho: "))
            if stock<0:
                raise ValueError(print("Số lượng sản phẩm tồn kho phải lớn hơn 0"))
            break
        except ValueError:
            print("Vui lòng nhập số")

    while True:
        try:
            minimum_stock = int(input("Nhập vào số lượng sản phẩm tồn kho tối thiểu: "))
            if minimum_stock<0:
                raise ValueError(print("Số lượng sản phẩm tồn kho tối thiểu phải lớn hơn 0"))
            break
        except ValueError:
            print("Vui lòng nhập số")

    total_price, status = caculate_ingredients(price,stock,minimum_stock)
    list_item.append({"id":id,"name":name,"price":price,"stock":stock,"minimum_stock":minimum_stock,"total_price":total_price,"status":status})
    print("Thêm sản phẩm thành công!")

def upadate_product(list_item):
    while True:
        id = input("Nhập vào mã sản phẩm muốn cập nhật: ")
        if id:
            break
        else:
            print("Mã SP không được để trống!")
    for item in list_item:
        if item["id"] == id:
            while True:
                try:
                    new_price = int(input("Nhập vào giá sản phẩm: "))
                    if new_price<0:
                        raise ValueError(print("Giá sản phẩm phải lớn hơn 0"))
                    break
                except ValueError:
                    print("Vui lòng nhập số")

            while True:
                try:
                    new_stock = int(input("Nhập vào số lượng sản phẩm tồn kho: "))
                    if new_stock<0:
                        raise ValueError(print("Số lượng sản phẩm tồn kho phải lớn hơn 0"))
                    break
                except ValueError:
                    print("Vui lòng nhập số")

            while True:
                try:
                    new_minimum_stock = int(input("Nhập vào số lượng sản phẩm tồn kho tối thiểu: "))
                    if new_minimum_stock<0:
                        raise ValueError(print("Số lượng sản phẩm tồn kho tối thiểu phải lớn hơn 0"))
                    break
                except ValueError:
                    print("Vui lòng nhập số")
            item["price"],item["stock"],item["minimum_stock"]=new_price,new_stock,new_minimum_stock
            print("Cập nhật sản phẩm thành công!")
            break
        else:
            print("Không tìm thấy sản phẩm")

def delete_product(list_item):
    while True:
        del_id = input("Nhập vào id sản phẩm muốn xóa: ")
        if del_id:
            break
        else:
            print("Mã SP không được để trống!")
    for item in list_item:
        if item["id"] == del_id:
            del_choice = input("Bạn có chắc muốn xóa (y/n): ").strip().lower()
            if del_choice == "y":
                list_item.remove(item)
                print("Xóa sản phẩm thành công!")
                break
            else:
                print("Đã hủy xóa")
                break
        else:
            print("Không tìm thấy sản phẩm")

def find_product(list_item):
    while True:
        find_input = input("Nhập vào id hoặc tên sản phẩm muốn tìm: ")
        if find_input:
            break
        else:
            print("Mã SP không được để trống!")
    for item in list_item:
        if item["id"] == find_input or find_input in item["name"]:
            print(f"{item["id"]:<8}| {item["name"]:<8}| {item["price"]:<14}| {item["stock"]:<17} | {item["minimum_stock"]:<18} | {item["total_price"]:<20} | {item["status"]}")
        else:
            print("Không tìm thấy sản phẩm")

def count_status_product(list_item):
    lv1,lv2,lv3,lv4=0,0,0,0
    for item in list_item:
        if item["status"]== "Hết hàng":
            lv1 += 1
        elif item["status"]== "Cảnh báo (Cần nhập hàng)":
            lv2 += 1
        elif item["status"]== "An toàn":
            lv3 += 1
        else:
            lv4 += 1
    
    print("Thống kê")
    print(f"Mức hết hàng: {lv1}")
    print(f"Mức cảnh báo: {lv2}")
    print(f"Mức an toàn: {lv3}")
    print(f"Mức quá tải: {lv4}")

def main():
    inventory = [{"id": "ad","name": "addgr","price": 123,"stock": 5,"minimum_stock": 5,"total_price": 123456,"status": "canh bao"}]
    while True:
        print("MENU".center(34,"="))
        print("""1. Hiển trị danh sách kho hàng
2. Khai báo sản phẩm mới
3. Cập nhật số lượng và giá vốn
4. Xóa sản phẩm khỏi danh mục
5. Tìm kiếm sản phẩm
6. Thống kê trạng thái kho hàng
7. Phân loại trạng thái tự động
8. Thoát""")
        print("="*34)
        choice = input("Chọn chức năng: ")
        match choice:
            case "1":
                show_inventory(inventory)
            case "2":
                add_product(inventory)
            case "3":
                upadate_product(inventory)
            case "4":
                delete_product(inventory)
            case "5":
                find_product(inventory)
            case "6":
                count_status_product(inventory)
            case "8":
                print("Kết thúc chương trình. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn lại (1-8)!")

if __name__ == "__main__":
    main()