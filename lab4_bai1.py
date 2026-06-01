# lab4_bai1.py
# Bài 1 - Greedy cơ bản


# Hàm 1: Activity Selection
def activity_selection(activities):
    """
    Chọn số lượng hoạt động tối đa không chồng lấp.

    Chiến lược greedy:
    - Sắp xếp hoạt động theo thời gian kết thúc tăng dần.
    - Luôn chọn hoạt động kết thúc sớm nhất có thể.
    """

    if not activities:
        return []

    # Sort theo thời gian kết thúc
    sorted_activities = sorted(activities, key=lambda x: x[1])

    # Chọn hoạt động đầu tiên
    selected = [sorted_activities[0]]
    last_finish = sorted_activities[0][1]

    # Duyệt các hoạt động còn lại
    for i in range(1, len(sorted_activities)):
        start, finish = sorted_activities[i]

        # Nếu hoạt động hiện tại không chồng lấp thì chọn
        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish

    return selected


# Độ phức tạp: O(n log n)
# Giải thích: Sắp xếp mất O(n log n), sau đó duyệt một lần mất O(n).


# Hàm 2: Coin Change Greedy
def coin_change_greedy(amount, coins):
    """
    Đổi tiền bằng greedy.

    Chiến lược greedy:
    - Luôn chọn mệnh giá lớn nhất có thể.
    - Lưu ý: Greedy chỉ luôn đúng với hệ tiền chuẩn.
    """

    sorted_coins = sorted(coins, reverse=True)

    count = 0
    result = []

    for coin in sorted_coins:
        while amount >= coin:
            amount -= coin
            count += 1
            result.append(coin)

    if amount == 0:
        return count, result

    return -1, []


# Độ phức tạp: O(n log n + amount / min_coin)
# Giải thích: Cần sort danh sách coins, sau đó lấy xu cho đến khi đổi hết tiền.


# Hàm 3: Fractional Knapsack
def fractional_knapsack(capacity, items):
    """
    Bài toán ba lô phân số.

    Chiến lược greedy:
    - Tính tỷ lệ value / weight.
    - Ưu tiên lấy vật có tỷ lệ giá trị/trọng lượng cao nhất.
    - Có thể lấy một phần của vật.
    """

    items_with_ratio = []

    for weight, value in items:
        ratio = value / weight
        items_with_ratio.append((weight, value, ratio))

    # Sort theo ratio giảm dần
    items_with_ratio.sort(key=lambda x: x[2], reverse=True)

    total_value = 0.0
    remaining_capacity = capacity
    result = []

    for weight, value, ratio in items_with_ratio:
        if remaining_capacity == 0:
            break

        # Nếu còn đủ sức chứa thì lấy toàn bộ vật
        if weight <= remaining_capacity:
            total_value += value
            remaining_capacity -= weight
            result.append((weight, value, 1.0))
        else:
            # Nếu không đủ thì lấy một phần
            fraction = remaining_capacity / weight
            total_value += value * fraction
            result.append((weight, value, fraction))
            remaining_capacity = 0

    return total_value, result


# Độ phức tạp: O(n log n)
# Giải thích: Tính ratio mất O(n), sort mất O(n log n), duyệt chọn vật mất O(n).


# Hàm 4: Minimum Number of Intervals to Remove
def min_intervals_remove(intervals):
    """
    Tìm số khoảng thời gian ít nhất cần xóa để phần còn lại không chồng lấp.

    Chiến lược greedy:
    - Tìm số khoảng tối đa có thể giữ lại bằng Activity Selection.
    - Số cần xóa = tổng số khoảng - số khoảng giữ lại.
    """

    if not intervals:
        return 0

    max_keep = activity_selection(intervals)
    num_remove = len(intervals) - len(max_keep)

    return num_remove


# Độ phức tạp: O(n log n)
# Giải thích: Bài này dùng lại activity_selection nên độ phức tạp chính là O(n log n).


# =========================
# TEST HÀM 1
# =========================

print("=== Test Activity Selection ===")

activities1 = [
    (1, 4),
    (3, 5),
    (0, 6),
    (5, 7),
    (3, 9),
    (5, 9),
    (6, 10),
    (8, 11),
    (8, 12),
    (2, 14),
    (12, 16)
]

result1 = activity_selection(activities1)
print("Hoạt động được chọn:", result1)
print("Số lượng:", len(result1))

activities2 = [
    (1, 3),
    (2, 4),
    (3, 5),
    (4, 6)
]

result2 = activity_selection(activities2)
print("\nHoạt động được chọn:", result2)
print("Số lượng:", len(result2))


# =========================
# TEST HÀM 2
# =========================

print("\n=== Test Coin Change Greedy ===")

amount1 = 63
coins1 = [25, 10, 5, 1]
count1, detail1 = coin_change_greedy(amount1, coins1)
print("Số tiền:", amount1)
print("Số xu:", count1)
print("Chi tiết:", detail1)

amount2 = 370
coins2 = [500, 200, 100, 50, 20, 10]
count2, detail2 = coin_change_greedy(amount2, coins2)
print("\nSố tiền:", amount2)
print("Số xu:", count2)
print("Chi tiết:", detail2)

amount3 = 30
coins3 = [25, 10, 1]
count3, detail3 = coin_change_greedy(amount3, coins3)
print("\nSố tiền:", amount3)
print("Số xu greedy:", count3)
print("Chi tiết greedy:", detail3)
print("Lưu ý: Với coins [25, 10, 1], greedy chọn 25 + năm đồng 1.")
print("Nhưng tối ưu thật là 10 + 10 + 10, chỉ cần 3 xu.")


# =========================
# TEST HÀM 3
# =========================

print("\n=== Test Fractional Knapsack ===")

capacity1 = 50
items1 = [
    (10, 60),
    (20, 100),
    (30, 120)
]

total1, result_knap1 = fractional_knapsack(capacity1, items1)
print("Sức chứa:", capacity1)
print("Giá trị tối đa:", total1)
print("Chi tiết:")
for weight, value, fraction in result_knap1:
    print(f"Vật weight={weight}, value={value}: lấy {fraction * 100:.1f}%")

capacity2 = 60
items2 = [
    (10, 500),
    (20, 300),
    (30, 400)
]

total2, result_knap2 = fractional_knapsack(capacity2, items2)
print("\nSức chứa:", capacity2)
print("Giá trị tối đa:", total2)
print("Chi tiết:")
for weight, value, fraction in result_knap2:
    print(f"Vật weight={weight}, value={value}: lấy {fraction * 100:.1f}%")


# =========================
# TEST HÀM 4
# =========================

print("\n=== Test Minimum Intervals Remove ===")

intervals1 = [
    (1, 2),
    (2, 3),
    (3, 4),
    (1, 3)
]

remove1 = min_intervals_remove(intervals1)
print("Intervals:", intervals1)
print("Số khoảng cần xóa:", remove1)

intervals2 = [
    (1, 2),
    (1, 2),
    (1, 2)
]

remove2 = min_intervals_remove(intervals2)
print("\nIntervals:", intervals2)
print("Số khoảng cần xóa:", remove2)

intervals3 = [
    (1, 100),
    (11, 22),
    (1, 11),
    (2, 12)
]

remove3 = min_intervals_remove(intervals3)
print("\nIntervals:", intervals3)
print("Số khoảng cần xóa:", remove3)