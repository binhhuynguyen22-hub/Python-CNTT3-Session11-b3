'''
Phân tích và thiết kế giải pháp
1. Phân tích Input / Output
Input
Dữ liệu ban đầu
Một danh sách sản phẩm (list)
Mỗi sản phẩm là một dictionary gồm:
product_id : mã sản phẩm (string)
product_name : tên sản phẩm (string)
price : giá bán (int)
quantity : số lượng tồn kho (int)
Dữ liệu người dùng nhập
Lựa chọn menu từ 1 → 5
Mã sản phẩm
Tên sản phẩm
Giá sản phẩm
Số lượng sản phẩm
Output

Chương trình cần hiển thị:

Danh sách sản phẩm hiện tại
Thông báo thêm sản phẩm thành công
Thông báo cập nhật thành công
Thông báo xóa thành công
Thông báo lỗi:
Mã sản phẩm bị trùng
Không tìm thấy mã sản phẩm
Giá hoặc số lượng không hợp lệ
Lựa chọn menu không hợp lệ
Thông báo thoát chương trình
2. Đề xuất giải pháp
Chức năng 1 — Hiển thị danh sách sản phẩm
Cách xử lý
Kiểm tra danh sách sản phẩm có rỗng hay không.
Nếu có dữ liệu:
Duyệt từng sản phẩm trong danh sách.
Hiển thị đầy đủ thông tin sản phẩm.
Nếu rỗng:
In thông báo danh sách trống.
Kiến thức sử dụng
for
enumerate()
truy cập dictionary
Chức năng 2 — Thêm sản phẩm mới
Cách xử lý
Bước 1: Nhập dữ liệu

Người dùng nhập:

mã sản phẩm
tên sản phẩm
giá
số lượng
Bước 2: Chuẩn hóa mã sản phẩm
Xóa khoảng trắng ở đầu và cuối.
Chuyển mã sản phẩm thành chữ hoa.

Ví dụ:

" sp004 " → "SP004"
Bước 3: Kiểm tra mã bị trùng
Duyệt danh sách sản phẩm.
So sánh mã vừa nhập với mã đã tồn tại.
Nếu trùng:
Thông báo lỗi.
Không thêm sản phẩm.
Bước 4: Kiểm tra giá và số lượng
Giá và số lượng phải:
là số nguyên
lớn hơn 0

Nếu nhập:

chữ cái
số âm
số 0

→ báo lỗi dữ liệu không hợp lệ.

Bước 5: Thêm sản phẩm
Tạo dictionary mới.
Thêm vào cuối danh sách.
Chức năng 3 — Cập nhật thông tin sản phẩm
Cách xử lý
Bước 1: Nhập mã sản phẩm cần cập nhật
Chuẩn hóa mã sản phẩm.
Bước 2: Kiểm tra sản phẩm tồn tại
Duyệt danh sách sản phẩm.
Nếu tìm thấy:
cho phép cập nhật:
tên sản phẩm
giá
số lượng
Nếu không tìm thấy:
thông báo lỗi.
Bước 3: Kiểm tra dữ liệu cập nhật
Giá và số lượng mới phải hợp lệ.
Nếu không hợp lệ:
báo lỗi.
Chức năng 4 — Xóa sản phẩm
Cách xử lý
Bước 1: Nhập mã sản phẩm cần xóa
Chuẩn hóa mã sản phẩm.
Bước 2: Kiểm tra sản phẩm tồn tại
Duyệt danh sách sản phẩm.
Nếu tìm thấy:
xóa sản phẩm khỏi danh sách.
Nếu không:
báo lỗi.
Chức năng 5 — Thoát chương trình
Cách xử lý
Khi người dùng chọn 5:
hiển thị thông báo thoát.
kết thúc chương trình.
'''
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

choice = 0

while choice != "5":
    print("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
""")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":
            if product_list == []:
                print("Danh sách sản phẩm hiện đang trống")
            else:
                print("Danh sách sản phẩm hiện tại:")

                for i, value in enumerate(product_list):
                    print(
                        f"{i+1}. "
                        f"Mã SP: {value['product_id']} | "
                        f"Tên: {value['product_name']} | "
                        f"Giá: {value['price']} | "
                        f"Số lượng: {value['quantity']}"
                    )

        case "2":
            check = False

            new_pro_id = input("Nhập mã sản phẩm: ").strip().upper()

            for product in product_list:
                if product["product_id"] == new_pro_id:
                    check = True
                    break

            if check:
                print("Mã sản phẩm bị trùng")

            else:
                new_pro_name = input("Nhập tên sản phẩm: ")

                new_pro_price = input("Nhập giá sản phẩm: ")

                if not new_pro_price.isdigit() or int(new_pro_price) <= 0:
                    print("Giá không hợp lệ")

                else:
                    new_pro_quantity = input("Nhập số lượng sản phẩm: ")

                    if not new_pro_quantity.isdigit() or int(new_pro_quantity) <= 0:
                        print("Số lượng không hợp lệ")

                    else:
                        new_product = {
                            "product_id": new_pro_id,
                            "product_name": new_pro_name,
                            "price": int(new_pro_price),
                            "quantity": int(new_pro_quantity)
                        }

                        product_list.append(new_product)

                        print("Thêm sản phẩm thành công")

        case "3":
            update_id = input(
                "Nhập mã sản phẩm cần cập nhật: "
            ).strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == update_id:
                    found = True

                    new_name = input("Nhập tên mới: ")

                    new_price = input("Nhập giá mới: ")

                    if not new_price.isdigit() or int(new_price) <= 0:
                        print("Giá không hợp lệ")
                        break

                    new_quantity = input("Nhập số lượng mới: ")

                    if not new_quantity.isdigit() or int(new_quantity) <= 0:
                        print("Số lượng không hợp lệ")
                        break

                    product["product_name"] = new_name
                    product["price"] = int(new_price)
                    product["quantity"] = int(new_quantity)

                    print("Cập nhật sản phẩm thành công")
                    break

            if not found:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")

        case "4":
            delete_id = input(
                "Nhập mã sản phẩm cần xóa: "
            ).strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == delete_id:
                    product_list.remove(product)
                    found = True

                    print("Xóa sản phẩm thành công")
                    break

            if not found:
                print("Không tìm thấy mã sản phẩm cần xoá!")

        case "5":
            print("Thoát chương trình")

        case _:
            print("Lựa chọn không hợp lệ")