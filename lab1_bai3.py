# lab1_bai3.py
# Bài 3 - Tối ưu thuật toán từ O(n^2) xuống O(n)

import time
import random


# Cách 1: Brute force - duyệt tất cả các cặp
def two_sum_quadratic(arr, target):
    n = len(arr)

    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == target:
                return (i, j)

    return None


# Độ phức tạp: O(n^2)
# Giải thích: Với mỗi i, chương trình lại duyệt các j phía sau i.
# Số cặp cần kiểm tra xấp xỉ n(n-1)/2 nên độ phức tạp là O(n^2).


# Cách 2: Tối ưu bằng dictionary
def two_sum_linear(arr, target):
    seen = {}  # key: giá trị đã gặp, value: chỉ số của giá trị đó

    for i in range(len(arr)):
        complement = target - arr[i]

        if complement in seen:
            return (seen[complement], i)

        seen[arr[i]] = i

    return None


# Độ phức tạp: O(n)
# Giải thích: Chỉ duyệt mảng 1 lần.
# Mỗi lần kiểm tra complement trong dictionary trung bình là O(1), nên tổng là O(n).


# Test đơn giản
arr_test = [2, 7, 11, 15]
target_test = 9

print("Test mảng nhỏ:")
print("Kết quả O(n^2):", two_sum_quadratic(arr_test, target_test))
print("Kết quả O(n):", two_sum_linear(arr_test, target_test))


# So sánh thời gian chạy
print("\nSo sánh thời gian chạy:")

# Bản O(n^2) nên test với mảng nhỏ để tránh chạy quá lâu
small_arr = list(range(5000))
random.shuffle(small_arr)
small_target = small_arr[123] + small_arr[987]

start = time.perf_counter()
result_quadratic = two_sum_quadratic(small_arr, small_target)
end = time.perf_counter()

print("Kết quả O(n^2):", result_quadratic)
print("Thời gian O(n^2):", end - start)


# Bản O(n) có thể test với mảng lớn hơn
big_arr = list(range(100000))
random.shuffle(big_arr)
big_target = big_arr[123] + big_arr[9876]

start = time.perf_counter()
result_linear = two_sum_linear(big_arr, big_target)
end = time.perf_counter()

print("Kết quả O(n):", result_linear)
print("Thời gian O(n):", end - start)