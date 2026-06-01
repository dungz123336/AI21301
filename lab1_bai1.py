# lab1_bai1.py
# Bài 1 - Phân tích độ phức tạp


# Snippet 1 – Vòng lặp for đơn
def snippet_1(n):
    total = 0  # 1 phép gán

    for i in range(n):  # lặp n lần
        total = total + 1

    return total


# Độ phức tạp: O(n)
# Giải thích: Vòng for chạy n lần, mỗi lần chỉ thực hiện 1 phép cộng/gán cố định.


# Snippet 2 – Vòng lặp for lồng nhau
def snippet_2(n):
    count = 0

    for i in range(n):
        for j in range(n):
            count += 1

    return count


# Độ phức tạp: O(n^2)
# Giải thích: Có 2 vòng for lồng nhau, mỗi vòng chạy n lần.
# Tổng số lần lặp là n * n = n^2.


# Snippet 3 – Vòng while chia đôi n
def snippet_3(n):
    steps = 0

    while n > 0:
        n = n // 2
        steps += 1

    return steps


# Độ phức tạp: O(log n)
# Giải thích: Mỗi lần lặp, n bị chia đôi.
# Số lần chia đôi n về 0/1 xấp xỉ log2(n).


# Snippet 4 – Vòng for + hàm gọi O(1)
def constant_work():
    x = 1
    y = 2
    z = x + y
    return z


def snippet_4(n):
    for i in range(n):
        constant_work()


# Độ phức tạp: O(n)
# Giải thích: Hàm constant_work() luôn thực hiện số thao tác cố định O(1).
# Vòng for gọi hàm này n lần nên tổng thời gian là O(n).


# Test thử
print("Snippet 1:", snippet_1(5))
print("Snippet 2:", snippet_2(5))
print("Snippet 3:", snippet_3(16))
snippet_4(5)
print("Snippet 4 chạy xong")