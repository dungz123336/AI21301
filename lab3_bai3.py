# lab3_bai3.py
# Bài 3 - Subset Sum với pruning nâng cao

import time


class Counter:
    """
    Class dùng để đếm số lần gọi hàm và số nhánh bị cắt
    """

    def __init__(self):
        self.total_calls = 0
        self.pruned = 0
        self.solutions = 0

    def report(self):
        print(f"Tổng số lần gọi hàm: {self.total_calls}")
        print(f"Số nhánh đã cắt tỉa: {self.pruned}")
        print(f"Số lời giải tìm được: {self.solutions}")

        total = self.total_calls + self.pruned
        if total > 0:
            rate = self.pruned / total * 100
            print(f"Tỷ lệ cắt: {rate:.2f}%")


def subset_sum_basic(nums, target):
    """
    Subset Sum cơ bản - KHÔNG có pruning.
    Tìm tất cả tập con có tổng bằng target.
    """

    result = []
    counter = Counter()

    def backtrack(start, path, current_sum):
        counter.total_calls += 1

        # Base case: nếu tổng hiện tại bằng target thì lưu kết quả
        if current_sum == target:
            result.append(path.copy())
            counter.solutions += 1
            return

        # Recursive case: thử thêm các số từ vị trí start
        for i in range(start, len(nums)):
            # CHOOSE
            path.append(nums[i])

            # EXPLORE
            backtrack(i + 1, path, current_sum + nums[i])

            # UNCHOOSE
            path.pop()

    backtrack(0, [], 0)
    return result, counter


def subset_sum_pruning(nums, target):
    """
    Subset Sum có pruning.
    Dùng 4 kỹ thuật:
    1. Early termination
    2. Sort và break
    3. Skip duplicates
    4. Remaining check
    """

    nums = sorted(nums)
    result = []
    counter = Counter()

    def backtrack(start, path, current_sum):
        counter.total_calls += 1

        # Base case: nếu tổng bằng target thì lưu kết quả
        if current_sum == target:
            result.append(path.copy())
            counter.solutions += 1
            return

        # Pruning 1: nếu tổng đã vượt target thì dừng
        if current_sum > target:
            counter.pruned += 1
            return

        # Pruning 4: nếu cộng hết phần còn lại vẫn không đủ target thì dừng
        remaining_sum = sum(nums[start:])
        if current_sum + remaining_sum < target:
            counter.pruned += 1
            return

        # Recursive case: thử từng số từ vị trí start
        for i in range(start, len(nums)):

            # Pruning 3: bỏ qua số trùng để tránh kết quả lặp
            if i > start and nums[i] == nums[i - 1]:
                counter.pruned += 1
                continue

            # Pruning 2: vì nums đã sort, nếu cộng số hiện tại vượt target thì break
            if current_sum + nums[i] > target:
                counter.pruned += 1
                break

            # CHOOSE
            path.append(nums[i])

            # EXPLORE
            backtrack(i + 1, path, current_sum + nums[i])

            # UNCHOOSE
            path.pop()

    backtrack(0, [], 0)
    return result, counter


def compare_subset_sum(nums, target):
    """
    So sánh Subset Sum cơ bản và Subset Sum có pruning
    """

    print(f"\n{'=' * 60}")
    print(f"So sánh Subset Sum với target = {target}")
    print(f"Danh sách nums = {nums}")
    print(f"{'=' * 60}")

    print("\n[1] KHÔNG có pruning:")
    start = time.time()
    result1, counter1 = subset_sum_basic(nums, target)
    time1 = time.time() - start

    counter1.report()
    print(f"Thời gian chạy: {time1:.6f}s")
    print(f"Một số kết quả đầu:", result1[:10])

    print("\n[2] CÓ pruning:")
    start = time.time()
    result2, counter2 = subset_sum_pruning(nums, target)
    time2 = time.time() - start

    counter2.report()
    print(f"Thời gian chạy: {time2:.6f}s")
    print(f"Một số kết quả đầu:", result2[:10])

    if time2 > 0:
        print(f"\nTốc độ tăng: {time1 / time2:.2f}x")

    print(f"Số kết quả bản basic: {len(result1)}")
    print(f"Số kết quả bản pruning: {len(result2)}")


# Test nhỏ
nums1 = [2, 3, 5, 7]
target1 = 10
compare_subset_sum(nums1, target1)

# Test lớn theo yêu cầu đề
nums2 = list(range(1, 20))
target2 = 50
compare_subset_sum(nums2, target2)

# Test có số trùng để thấy skip duplicates hoạt động
nums3 = [1, 2, 2, 3, 4, 5]
target3 = 5
compare_subset_sum(nums3, target3)