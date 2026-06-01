# lab2_bai1.py
# Bài 1 - Viết hàm đệ quy cơ bản


# Hàm 1: Tính tổng từ 1 đến n
def sum_to_n(n):
    """
    Tính tổng 1 + 2 + ... + n bằng đệ quy
    """

    # Base case: nếu n = 0 thì tổng bằng 0
    if n == 0:
        return 0

    # Base case: nếu n = 1 thì tổng bằng 1
    if n == 1:
        return 1

    # Recursive case: tổng từ 1 đến n = n + tổng từ 1 đến n-1
    return n + sum_to_n(n - 1)


# Độ phức tạp: O(n)
# Giải thích: Hàm gọi đệ quy từ n giảm dần về 1, nên có khoảng n lần gọi.


# Hàm 2: Tính n mũ k
def power(n, k):
    """
    Tính n^k bằng đệ quy
    """

    # Base case: số nào mũ 0 cũng bằng 1
    if k == 0:
        return 1

    # Base case: 0 mũ k với k > 0 thì bằng 0
    if n == 0:
        return 0

    # Recursive case: n^k = n * n^(k-1)
    return n * power(n, k - 1)


# Độ phức tạp: O(k)
# Giải thích: Hàm giảm k đi 1 sau mỗi lần gọi, nên gọi đệ quy k lần.


# Hàm 3: Đảo ngược chuỗi
def reverse_string(s):
    """
    Đảo ngược chuỗi bằng đệ quy
    """

    # Base case: chuỗi rỗng hoặc 1 ký tự thì trả về chính nó
    if len(s) <= 1:
        return s

    # Recursive case: đảo phần còn lại rồi cộng ký tự đầu vào cuối
    return reverse_string(s[1:]) + s[0]


# Độ phức tạp: O(n)
# Giải thích: Với n là độ dài chuỗi, hàm gọi đệ quy qua từng ký tự một lần.


# Hàm 4: Kiểm tra chuỗi palindrome
def is_palindrome(s):
    """
    Kiểm tra chuỗi có phải palindrome không bằng đệ quy
    """

    # Base case: chuỗi rỗng hoặc 1 ký tự luôn là palindrome
    if len(s) <= 1:
        return True

    # Nếu ký tự đầu và cuối khác nhau thì không phải palindrome
    if s[0] != s[-1]:
        return False

    # Recursive case: kiểm tra tiếp phần giữa của chuỗi
    return is_palindrome(s[1:-1])


# Độ phức tạp: O(n)
# Giải thích: Mỗi lần gọi sẽ bỏ đi 2 ký tự đầu và cuối, tối đa khoảng n/2 lần gọi.


# Test
print("sum_to_n(5):", sum_to_n(5))
print("sum_to_n(10):", sum_to_n(10))
print("sum_to_n(100):", sum_to_n(100))

print("power(2, 5):", power(2, 5))
print("power(3, 4):", power(3, 4))
print("power(5, 0):", power(5, 0))

print("reverse_string('hello'):", reverse_string("hello"))
print("reverse_string('python'):", reverse_string("python"))
print("reverse_string('a'):", reverse_string("a"))
print("reverse_string(''):", reverse_string(""))

print("is_palindrome('racecar'):", is_palindrome("racecar"))
print("is_palindrome('madam'):", is_palindrome("madam"))
print("is_palindrome('hello'):", is_palindrome("hello"))
print("is_palindrome('abba'):", is_palindrome("abba"))
print("is_palindrome('python'):", is_palindrome("python"))
print("is_palindrome('noon'):", is_palindrome("noon"))