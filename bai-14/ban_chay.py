"""Bảng xếp hạng sản phẩm bán chạy của gian hàng Shopee."""

import timeit

def top_k_v1(sales, k):
    """Giải pháp thứ nhất của bạn. Trả về list k bộ (mã, số lượng bán) bán chạy nhất (xem đề, mục 2.1)."""
    if not sales or k <= 0:
        return []
    
    sorted_list = sorted(sales, key=lambda item: item["sold"], reverse=True)  # lambda: Tạo một hàm rút gọn, duyệt qua sales, trả về giá bán
    result = []
    for item in sorted_list[:k]:
        code = item["code"]
        sold = item["sold"]
        result.append((code, sold))  # append thêm một phần tử, nếu muốn thêm nhiều giá trị thành một phần tử thì phải gộp chúng vào tuple hoặc list
    return result



def top_k_v2(sales, k):
    """Giải pháp thứ hai của bạn, khác cách làm với giải pháp thứ nhất. Trả về như mục 2.1."""
    if not sales or k <= 0:
        return []

    top = []
    for item in sales:   # dùng tìm kiếm nhị phân để bắt đầu chèn
        left = 0
        right = len(top)
        while left < right:
            mid = (left+right) // 2

            if item["sold"] <= top[mid][1]: # chỗ nì dễ nhầm item là dict ruy cập bằng key: item["sold"], result là List chứa tuple truy cập bằng index: result[mid][1]
                left = mid + 1
            else:
                right = mid
        top.insert(left, (item["code"], item["sold"]))  # .insert dùng để thêm một phần tử vào vị trí bất kỳ trong danh sách (list)
    
        if len(top) > k:
            top.pop()
    return top    
        


def top_message(sales, k):
    """Trả về thông báo bảng xếp hạng, dùng giải pháp bạn chọn (xem đề, mục 2.2)."""
    if k <= 0:
        return "Số sản phẩm cần xếp hạng phải lớn hơn 0."
    if not sales:
        return "Gian hàng chưa bán được sản phẩm nào."
    result = top_k_v2(sales, k)
    message = ""

    for code, sold in result:
        message += f'{code} ({sold}), '
    message = message.rstrip(", ")   # xóa dấu, và khoảng trống ở cuối

    return f'Top {len(result)} bán chạy: {message}'


if __name__ == "__main__":
    sales = [
        {"code": "SP01", "sold": 95},
        {"code": "SP02", "sold": 40},
        {"code": "SP03", "sold": 120},
        {"code": "SP04", "sold": 7},
        {"code": "SP05", "sold": 95},
        {"code": "SP06", "sold": 60},
    ]
    print("Top 3 (cách 1):", top_k_v1(sales, 3))
    print("Top 3 (cách 2):", top_k_v2(sales, 3))
    print(top_message(sales, 3))
    print(top_message(sales, 10))
    print(top_message(sales, 0))
    print(top_message([], 3))
    print("Thứ tự gốc giữ nguyên:", [s["code"] for s in sales])

# time_v1 = timeit.timeit(lambda: top_k_v1(sales, 3000), number=100)  # number là số lần đoạn code được chạy lặp lại khi đo thời gian bằng timeit
# time_v2 = timeit.timeit(lambda: top_k_v2(sales, 3000), number=100)  # Chạy nhiều lần giúp kết quả đo ổn định và đáng tin cậy hơn
# print("Thời gian cách 1:", time_v1)
# print("Thời gian cách 2:", time_v2)
