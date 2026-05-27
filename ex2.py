express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
# Danh sách ban đầu gồm: "GE101", "GE102-WRONG", "GE103-CANCEL"

# Thêm "GE104" vào cuối danh sách
express_orders.append("GE104")
print(f"{express_orders}")

# Chèn "GE100-FAST" vào đầu danh sách vì đây là đơn hỏa tốc
express_orders.insert(1, "GE100-FAST")
print(express_orders)

# Sửa "GE102-WRONG" thành "GE102-UPDATED"
express_orders[2] = "GE102-UPDATED"
print(express_orders)

# Xóa "GE103-CANCEL" vì khách đã hủy đơn.
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra khỏi danh sách bằng pop(0) và lưu vào biến current_order.
current_order = express_orders.pop(0)
print(current_order)

# Lỗi: Đơn hàng hỏa tốc "GE100-FAST" vẫn còn trong danh sách, trong khi đáng lẽ phải được lấy ra để giao trước.
#    : Đơn hàng đang giao lại là "GE104", không phải "GE100-FAST".
# Do trong code lỗi ban đầu, pop() không được truyền chỉ số, và cũng không có biến chứa kết quả nên gây là lỗi hiển thị

# Lỗi: Đơn hàng "GE103-CANCEL" vẫn còn trong danh sách, trong khi đáng lẽ phải bị xóa.
# -> Tương tự lỗi trên bị ko có biến chứa

# Lỗi: Mã "GE101" bị sửa nhầm thành "GE102-UPDATED".
# Do tên mã GE000 nên chỉ số những đơn đằng sau được tăng thêm một nên nếu giữ nguyên thì sẽ sai