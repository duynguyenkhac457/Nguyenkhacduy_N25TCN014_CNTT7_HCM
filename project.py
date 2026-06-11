list_works = [{
    "id": "TS001",
    "mission": "Thiet ke giao dien App",
    "name": "Nguyen Van A",
    "day_expected": 10,
    "day_real": 14,
    "difference_day": 4,
    "status": "Quá hạn"
}]


def menu():
    print("""
1. Hiển thị danh sách công việc
2. Thêm mới công việc
3. Cập nhật tiến độ thực tế
4. Xóa công việc khỏi dự án
5. Tìm kiếm công việc
6. Thống kê lại trạng thái
7. Phân loại tiến độ tự động
8. thoát chương trình
""")
    

def display_work():
    if list_works == "":
        print("Danh sách rỗng!")
        return
    print("--- DANH SÁCH ---")
    print(f"{'ID':<5} | {'Tên Công việc':<25} | {'Tên Nhân  Viên':<15} | {' Ngày Dự kiến':<15} | {'Ngày Thực Tế':<15} | {'Tiến độ':<15} | {'Trạng Thái':<15}")
    for works in list_works:
        print(f"{works["id"]:<5} | {works["mission"]:<25} | {works["name"]:<15} | {works["day_expected"]:<15} | {works["day_real"]:<15} | {works["difference_day"]:<15} | {works["status"]:<15}")



def add_works():
    add_id = input("Nhập MÃ công việc: ")
    add_id = add_id.upper().strip()
    if add_id == "":
        print("Không được để trống!")
        return

    add_works = input("Nhập Tên công việc: ")
    if add_works == "":
        print("Không được để trống!")
        return
    add_name = input("Nhập tên NV thực hiện: ")
    if add_name == "":
        print("Không được để trống!")
        return
    add_day_expected = input("Nhập ngày số ngày dự kiến: ")
    if add_day_expected == "":
        print("Không được để trống!")
        return
    add_day_real = input("Nhập số ngày thực tế: ")
    if add_day_real == "":
        print("Không được để trống!")
        return

    add_day_real = int(add_day_real)
    add_day_expected = int(add_day_expected)

    add_day_difference = add_day_real - add_day_expected
    if add_day_difference == 0:
        result = "Bình thường"
    elif 1 < add_day_difference < 3:
        result = "Cần tăng tốc"
    elif add_day_difference > 3:
        result = "Quá hạn"
    else:
        result = "Hoàn thành sớm"

    new_list_works = {
        "id": add_id,
        "mission": add_works,
        "name": add_name,
        "day_expected": add_day_expected,
        "day_real": add_day_real,
        "difference_day": add_day_difference,
        "status": result
    }

    list_works.append(new_list_works)
    print("Đã thêm thành công!")


def update_works():
    found = False
    id_update = input("Nhập ID cần cập nhật: ")
    if id_update == "":
        print("Không được để trống!")
        return
    id_update = id_update.upper().strip()
    for update in list_works:
        if update["id"] ==  id_update:
            update["name"] = input("Nhập tên NV mới: ")
            update["day_expected"] = input("Nhập số ngày dự kiến: ")
            update["day_real"] = input("Nhập số ngày thực tế: ")
            found = True
            print("Đã cập nhật thành công!")
    if not found:
        print("Không tìm thấy mã ID công việc!!!")



def delete_works():
    found = False
    id_delete = input("Nhập ID cần xóa: ")
    if id_delete == "":
        print("Không được để trống!")
        return
    id_delete = id_delete.upper().strip()
    for delete in list_works:
        if delete["id"] ==  id_delete:
            id_delete.remove(list_works)
            found = True
            print("Đã xóa thành công nhân viên trên!")
    if not found:
        print("Không tìm thấy mã ID công việc!!!")

def search_works():
    found = False
    search_id = input("Nhập ID cần tìm: ")
    if search_id == "":
        print("Không được để trống!")
        return
    search_id = search_id.upper().strip()
    for search in list_works:
        if search["id"] ==  search_id:
            print("Đã Tìm thấy NV có ID")
            print(f"{'ID':<5} | {'Tên Công việc':<25} | {'Tên Nhân  Viên':<15} | {' Ngày Dự kiến':<15} | {'Ngày Thực Tế':<15} | {'Tiến độ':<15} | {'Trạng Thái':<15}")
            print(f"{search["id"]:<5} | {search["mission"]:<25} | {search["name"]:<15} | {search["day_expected"]:<15} | {search["day_real"]:<15} | {search["difference_day"]:<15} | {search["status"]:<15}")
            found = True
    if not found:
        print("Không tìm thấy mã ID công việc!!!")



def main():
    while True:
        menu()
        choice = input("Nhập chức năng (1 - 8): ")
        match(choice):
            case "1":
                display_work()
            case "2":
                add_works()
            case "3":
                update_works()
            case "4":
                delete_works()
            case  "5":
                search_works()
            case "8":
                print("Đã thoát chương trình!")
                break
            case _:
                print("Không hợp lệ!")


main()