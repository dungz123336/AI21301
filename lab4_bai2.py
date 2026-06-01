# lab4_bai2.py
# Bài 2 - Meeting Rooms và so sánh Greedy vs DP

import heapq
import time


def min_meeting_rooms(meetings):
    """
    Tìm số phòng họp tối thiểu cần thiết.

    Chiến lược greedy:
    - Sort các cuộc họp theo thời gian bắt đầu.
    - Dùng min heap để lưu thời gian kết thúc của các phòng đang dùng.
    - Nếu phòng kết thúc sớm nhất <= thời gian bắt đầu cuộc họp mới thì tái sử dụng phòng.
    """

    if not meetings:
        return 0

    meetings = sorted(meetings, key=lambda x: x[0])

    # Heap lưu thời gian kết thúc của các phòng đang dùng
    heap = []

    # Thêm cuộc họp đầu tiên
    heapq.heappush(heap, meetings[0][1])

    # Duyệt các cuộc họp còn lại
    for i in range(1, len(meetings)):
        start, end = meetings[i]

        # Nếu phòng có thời gian kết thúc sớm nhất đã trống
        if start >= heap[0]:
            heapq.heappop(heap)

        # Thêm thời gian kết thúc của cuộc họp hiện tại
        heapq.heappush(heap, end)

    return len(heap)


# Độ phức tạp: O(n log n)
# Giải thích: Sort mất O(n log n), mỗi lần push/pop heap mất O(log n).


def coin_change_greedy(amount, coins):
    """
    Coin Change dùng Greedy.

    Chiến lược:
    - Chọn mệnh giá lớn nhất có thể trước.
    - Có thể sai với hệ mệnh giá không chuẩn.
    """

    coins = sorted(coins, reverse=True)
    result = []
    count = 0

    for coin in coins:
        while amount >= coin:
            amount -= coin
            count += 1
            result.append(coin)

    if amount == 0:
        return count, result

    return -1, []


def coin_change_dp(amount, coins):
    """
    Coin Change với Dynamic Programming.

    dp[i] = số xu ít nhất để đổi được số tiền i.
    Công thức:
    dp[i] = min(dp[i], dp[i - coin] + 1)
    """

    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    if dp[amount] == float("inf"):
        return -1

    return dp[amount]


# Độ phức tạp DP: O(amount * số_mệnh_giá)
# Giải thích: Với mỗi số tiền từ 1 đến amount, ta thử qua tất cả mệnh giá coin.


def compare_coin_change(amount, coins):
    """
    So sánh Coin Change Greedy và Dynamic Programming.
    """

    print(f"\n{'=' * 60}")
    print(f"So sánh Coin Change: amount = {amount}, coins = {coins}")
    print(f"{'=' * 60}")

    print("\n[1] GREEDY:")
    start = time.time()
    greedy_result, greedy_detail = coin_change_greedy(amount, coins)
    greedy_time = time.time() - start

    print("Kết quả:", greedy_result, "xu")
    print("Chi tiết:", greedy_detail)
    print(f"Thời gian: {greedy_time:.6f}s")

    print("\n[2] DYNAMIC PROGRAMMING:")
    start = time.time()
    dp_result = coin_change_dp(amount, coins)
    dp_time = time.time() - start

    print("Kết quả:", dp_result, "xu")
    print(f"Thời gian: {dp_time:.6f}s")

    print("\n[3] SO SÁNH:")

    if greedy_result == dp_result:
        print("Greedy ĐÚNG - cho kết quả tối ưu.")
    else:
        print("Greedy SAI - không cho kết quả tối ưu.")
        print("DP mới là kết quả tối ưu.")

    if greedy_time > 0:
        print(f"Tốc độ: Greedy nhanh hơn khoảng {dp_time / greedy_time:.2f} lần")


# =========================
# TEST MEETING ROOMS
# =========================

print("=== Test Minimum Meeting Rooms ===")

meetings1 = [
    (0, 30),
    (5, 10),
    (15, 20)
]
print("Meetings:", meetings1)
print("Số phòng cần:", min_meeting_rooms(meetings1))

meetings2 = [
    (7, 10),
    (2, 4)
]
print("\nMeetings:", meetings2)
print("Số phòng cần:", min_meeting_rooms(meetings2))

meetings3 = [
    (1, 5),
    (2, 6),
    (4, 8),
    (9, 10)
]
print("\nMeetings:", meetings3)
print("Số phòng cần:", min_meeting_rooms(meetings3))


# =========================
# TEST COIN CHANGE
# =========================

compare_coin_change(67, [25, 10, 5, 1])

# Hệ mệnh giá lạ: Greedy sai
compare_coin_change(30, [25, 10, 1])

# Test thêm
compare_coin_change(11, [9, 6, 5, 1])