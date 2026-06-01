# lab2_bai3.py
# Bài 3 - Cài đặt Merge Sort

import time
import random


def merge_sort(arr):
    """
    Sắp xếp mảng bằng Merge Sort
    """

    # Base case: mảng có 0 hoặc 1 phần tử thì đã được sắp xếp
    if len(arr) <= 1:
        return arr

    # Divide: chia mảng thành 2 nửa
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # Conquer: đệ quy sắp xếp từng nửa
    left_sorted = merge_sort(left)
    right_sorted = merge_sort(right)

    # Combine: trộn 2 nửa đã sắp xếp
    return merge(left_sorted, right_sorted)


def merge(left, right):
    """
    Trộn 2 mảng đã sắp xếp thành 1 mảng đã sắp xếp
    """

    result = []
    i = 0
    j = 0

    # So sánh từng phần tử của left và right
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Thêm các phần tử còn lại của left nếu có
    while i < len(left):
        result.append(left[i])
        i += 1

    # Thêm các phần tử còn lại của right nếu có
    while j < len(right):
        result.append(right[j])
        j += 1

    return result


# Độ phức tạp: O(n log n)
# Giải thích: Mỗi lần merge_sort chia mảng làm đôi nên có log n tầng đệ quy.
# Ở mỗi tầng, việc trộn các phần tử tốn O(n), nên tổng là O(n log n).


# Test cơ bản
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = merge_sort(arr)

print("Mảng ban đầu:", arr)
print("Mảng sau khi sắp xếp:", sorted_arr)


# Phần nâng cao: đo thời gian thực thi
arr_small = [random.randint(1, 1000) for _ in range(100)]
arr_large = [random.randint(1, 10000) for _ in range(5000)]

start = time.time()
sorted_small = merge_sort(arr_small.copy())
time_small = time.time() - start
print(f"Thời gian sắp xếp 100 phần tử: {time_small:.6f}s")

start = time.time()
sorted_large = merge_sort(arr_large.copy())
time_large = time.time() - start
print(f"Thời gian sắp xếp 5000 phần tử: {time_large:.6f}s")


# So sánh với Python built-in sorted()
start = time.time()
sorted_builtin = sorted(arr_large)
time_builtin = time.time() - start
print(f"Thời gian Python sorted(): {time_builtin:.6f}s")