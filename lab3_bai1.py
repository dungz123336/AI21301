# lab3_bai1.py
# Bài 1 - Backtracking cơ bản


# Hàm 1: Tìm tất cả hoán vị
def permutations(nums):
    """
    Tìm tất cả hoán vị của nums
    """
    result = []

    def backtrack(path, remaining):
        # Base case: nếu path đã đủ số phần tử thì lưu kết quả
        if len(path) == len(nums):
            result.append(path.copy())
            return

        # Recursive case: thử chọn từng số còn lại
        for i in range(len(remaining)):
            # CHOOSE
            path.append(remaining[i])

            # EXPLORE
            new_remaining = remaining[:i] + remaining[i + 1:]
            backtrack(path, new_remaining)

            # UNCHOOSE
            path.pop()

    backtrack([], nums)
    return result


# Độ phức tạp: O(n! * n)
# Giải thích: Có n! hoán vị, mỗi lần lưu kết quả cần copy n phần tử.


# Hàm 2: Tìm tất cả tổ hợp k phần tử
def combinations(nums, k):
    """
    Tìm tất cả tổ hợp k phần tử từ nums
    """
    result = []

    def backtrack(start, path):
        # Base case: nếu đã chọn đủ k phần tử thì lưu kết quả
        if len(path) == k:
            result.append(path.copy())
            return

        # Recursive case: chọn các phần tử từ vị trí start trở đi
        for i in range(start, len(nums)):
            # CHOOSE
            path.append(nums[i])

            # EXPLORE
            backtrack(i + 1, path)

            # UNCHOOSE
            path.pop()

    backtrack(0, [])
    return result


# Độ phức tạp: O(C(n, k) * k)
# Giải thích: Có C(n,k) tổ hợp, mỗi tổ hợp có k phần tử cần copy.


# Hàm 3: Tìm tất cả tập con
def subsets(nums):
    """
    Tìm tất cả tập con của nums
    """
    result = []

    def backtrack(start, path):
        # Base case đặc biệt: lưu mọi path hiện tại vì path nào cũng là một tập con
        result.append(path.copy())

        # Recursive case: thử thêm các phần tử phía sau vào path
        for i in range(start, len(nums)):
            # CHOOSE
            path.append(nums[i])

            # EXPLORE
            backtrack(i + 1, path)

            # UNCHOOSE
            path.pop()

    backtrack(0, [])
    return result


# Độ phức tạp: O(2^n * n)
# Giải thích: Mỗi phần tử có 2 lựa chọn là chọn hoặc không chọn, nên có 2^n tập con.


# Hàm 4: In tất cả chuỗi nhị phân độ dài n
def binary_strings(n):
    """
    Tìm tất cả chuỗi nhị phân độ dài n
    """
    result = []

    def backtrack(path):
        # Base case: nếu path đủ n ký tự thì ghép lại thành chuỗi
        if len(path) == n:
            result.append("".join(path))
            return

        # Recursive case: mỗi vị trí thử chọn 0 hoặc 1
        for choice in ["0", "1"]:
            # CHOOSE
            path.append(choice)

            # EXPLORE
            backtrack(path)

            # UNCHOOSE
            path.pop()

    backtrack([])
    return result


# Độ phức tạp: O(2^n * n)
# Giải thích: Có 2^n chuỗi nhị phân, mỗi chuỗi dài n ký tự.


# Test
print("=== Test Permutations ===")
result1 = permutations([1, 2, 3])
print("Hoán vị của [1, 2, 3]:", result1)
print("Số hoán vị:", len(result1))

result2 = permutations([1, 2])
print("Hoán vị của [1, 2]:", result2)
print("Số hoán vị:", len(result2))


print("\n=== Test Combinations ===")
result3 = combinations([1, 2, 3, 4], 2)
print("Tổ hợp 2 từ [1, 2, 3, 4]:", result3)
print("Số tổ hợp:", len(result3))

result4 = combinations([1, 2, 3], 2)
print("Tổ hợp 2 từ [1, 2, 3]:", result4)
print("Số tổ hợp:", len(result4))


print("\n=== Test Subsets ===")
result5 = subsets([1, 2, 3])
print("Tập con của [1, 2, 3]:", result5)
print("Số tập con:", len(result5))

result6 = subsets([1, 2])
print("Tập con của [1, 2]:", result6)
print("Số tập con:", len(result6))


print("\n=== Test Binary Strings ===")
result7 = binary_strings(3)
print("Chuỗi nhị phân độ dài 3:", result7)
print("Số chuỗi:", len(result7))

result8 = binary_strings(2)
print("Chuỗi nhị phân độ dài 2:", result8)
print("Số chuỗi:", len(result8))