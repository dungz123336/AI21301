# lab2_bai2.py
# Bài 2 - Tối ưu Fibonacci với memoization

import time


# Phần A: Fibonacci đệ quy đơn giản
def fibonacci_naive(n):
    """
    Fibonacci đệ quy đơn giản - chậm
    F(n) = F(n-1) + F(n-2)
    """

    # Base case: F(0) = 0, F(1) = 1
    if n <= 1:
        return n

    # Recursive case
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)


# Độ phức tạp: O(2^n)
# Giải thích: Hàm gọi lại 2 nhánh fibonacci(n-1) và fibonacci(n-2),
# nhiều giá trị bị tính lặp lại nên rất chậm.


# Phần B: Fibonacci với memoization
def fibonacci_memo(n, memo=None):
    """
    Fibonacci dùng memoization - nhanh hơn
    """

    # Tạo dictionary memo nếu chưa có
    if memo is None:
        memo = {}

    # Nếu n đã được tính rồi thì trả về luôn
    if n in memo:
        return memo[n]

    # Base case
    if n <= 1:
        memo[n] = n
        return memo[n]

    # Recursive case: lưu kết quả vào memo để tránh tính lại
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


# Độ phức tạp: O(n)
# Giải thích: Mỗi giá trị Fibonacci từ 0 đến n chỉ được tính một lần,
# các lần sau lấy trực tiếp từ dictionary.


# Phần C: Fibonacci dùng vòng lặp
def fibonacci_iterative(n):
    """
    Fibonacci dùng vòng lặp, không dùng đệ quy
    """

    # Base case
    if n <= 1:
        return n

    prev = 0
    curr = 1

    for i in range(2, n + 1):
        next_value = prev + curr
        prev = curr
        curr = next_value

    return curr


# Độ phức tạp: O(n)
# Giải thích: Vòng lặp chạy từ 2 đến n nên thời gian là O(n).
# Không gian là O(1) vì chỉ dùng vài biến prev, curr, next_value.


# Test cơ bản
print("Fibonacci naive:")
print("F(10):", fibonacci_naive(10))
print("F(20):", fibonacci_naive(20))

print("\nFibonacci memo:")
print("F(10):", fibonacci_memo(10))
print("F(20):", fibonacci_memo(20))
print("F(100):", fibonacci_memo(100))

print("\nFibonacci iterative:")
print("F(10):", fibonacci_iterative(10))
print("F(20):", fibonacci_iterative(20))
print("F(100):", fibonacci_iterative(100))


# So sánh hiệu suất
print("\n--- So sánh hiệu suất ---")

start = time.time()
result1 = fibonacci_naive(30)
time1 = time.time() - start
print(f"Naive F(30) = {result1}, thời gian: {time1:.4f}s")

start = time.time()
result2 = fibonacci_memo(100)
time2 = time.time() - start
print(f"Memo F(100) = {result2}, thời gian: {time2:.6f}s")

start = time.time()
result3 = fibonacci_iterative(100)
time3 = time.time() - start
print(f"Iterative F(100) = {result3}, thời gian: {time3:.6f}s")