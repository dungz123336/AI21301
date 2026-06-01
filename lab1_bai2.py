# lab1_bai2.py
# Bài 2 - Phân tích độ phức tạp


# Snippet 5 – Vòng for với range(i)
def snippet_5(n):
    total = 0

    for i in range(n):
        for j in range(i):
            total += 1

    return total


# Độ phức tạp: O(n^2)
# Giải thích: Vòng trong chạy lần lượt 0, 1, 2, ..., n-1 lần.
# Tổng số lần lặp là n(n-1)/2, bỏ hằng số nên là O(n^2).


# Snippet 6 – Vòng while + for
def snippet_6(n):
    k = 1
    total = 0

    while k < n:
        for i in range(n):
            total += 1

        k = k * 2

    return total


# Độ phức tạp: O(n log n)
# Giải thích: Vòng while chạy khoảng log2(n) lần vì k được nhân đôi mỗi vòng.
# Mỗi lần while, vòng for bên trong chạy n lần nên tổng là n * log n.


# Snippet 7 – Duyệt list + toán tử in với list
def snippet_7(arr):
    count = 0

    for x in arr:
        if x in arr:
            count += 1

    return count


# Độ phức tạp: O(n^2)
# Giải thích: Vòng for chạy n lần.
# Mỗi lần kiểm tra x in arr với list có thể phải duyệt n phần tử, nên tổng là O(n^2).


# Snippet 8 – Dùng set để tối ưu phép in
def snippet_8(arr):
    s = set(arr)
    count = 0

    for x in arr:
        if x in s:
            count += 1

    return count


# Độ phức tạp: O(n)
# Giải thích: Tạo set từ list tốn O(n).
# Sau đó kiểm tra x in s trung bình O(1), vòng for chạy n lần nên tổng là O(n).


# Test thử
arr = [1, 2, 3, 4, 5]

print("Snippet 5:", snippet_5(5))
print("Snippet 6:", snippet_6(8))
print("Snippet 7:", snippet_7(arr))
print("Snippet 8:", snippet_8(arr))