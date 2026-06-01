# lab4_bai3.py
# Bài 3 - Matching Problems và Performance Analysis

import time
import random


def find_content_children(greed, cookies):
    """
    Assign Cookies.

    Chiến lược greedy:
    - Sort greed tăng dần.
    - Sort cookies tăng dần.
    - Dùng two pointers để đưa bánh nhỏ nhất có thể cho trẻ có độ tham nhỏ nhất.
    """

    greed = sorted(greed)
    cookies = sorted(cookies)

    child = 0
    cookie = 0
    satisfied = 0

    while child < len(greed) and cookie < len(cookies):
        # Nếu bánh hiện tại đủ làm trẻ hài lòng
        if cookies[cookie] >= greed[child]:
            satisfied += 1
            child += 1
            cookie += 1
        else:
            # Bánh quá nhỏ, thử bánh lớn hơn
            cookie += 1

    return satisfied


# Độ phức tạp: O(n log n + m log m)
# Giải thích: Sort hai mảng, sau đó dùng two pointers duyệt một lần.


def manhattan_distance(p1, p2):
    """
    Tính khoảng cách Manhattan giữa 2 điểm.
    """
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


def assign_bikes(workers, bikes):
    """
    Assign Bikes.

    Chiến lược greedy:
    - Tính tất cả khoảng cách giữa worker và bike.
    - Sort khoảng cách tăng dần.
    - Chọn cặp gần nhất nếu worker và bike chưa được dùng.
    """

    pairs = []

    for worker_index in range(len(workers)):
        for bike_index in range(len(bikes)):
            distance = manhattan_distance(workers[worker_index], bikes[bike_index])
            pairs.append((distance, worker_index, bike_index))

    # Sort theo distance, nếu bằng nhau thì theo worker_index, rồi bike_index
    pairs.sort()

    assigned_workers = set()
    assigned_bikes = set()
    assignment = []
    total_distance = 0

    for distance, worker_index, bike_index in pairs:
        if worker_index not in assigned_workers and bike_index not in assigned_bikes:
            assigned_workers.add(worker_index)
            assigned_bikes.add(bike_index)

            assignment.append((worker_index, bike_index, distance))
            total_distance += distance

            if len(assigned_workers) == len(workers):
                break

    return assignment, total_distance


# Độ phức tạp: O(W * B * log(W * B))
# Giải thích: Tạo tất cả cặp worker-bike rồi sort theo khoảng cách.


def activity_selection(activities):
    """
    Dùng lại Activity Selection để benchmark.
    """

    if not activities:
        return []

    activities = sorted(activities, key=lambda x: x[1])

    selected = [activities[0]]
    last_finish = activities[0][1]

    for i in range(1, len(activities)):
        start, finish = activities[i]

        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish

    return selected


def generate_test_data(n):
    """
    Tạo dữ liệu test ngẫu nhiên cho activity selection.
    """

    activities = []

    for i in range(n):
        start = random.randint(0, 100)
        duration = random.randint(1, 20)
        end = start + duration
        activities.append((start, end))

    return activities


def benchmark_activity_selection(sizes):
    """
    Đo thời gian chạy Activity Selection với nhiều kích thước input.
    """

    times = []

    for size in sizes:
        activities = generate_test_data(size)

        start = time.time()
        activity_selection(activities)
        elapsed = time.time() - start

        times.append(elapsed)
        print(f"n = {size}: {elapsed:.6f}s")

    return times


# =========================
# TEST ASSIGN COOKIES
# =========================

print("=== Test Assign Cookies ===")

greed1 = [1, 2, 3]
cookies1 = [1, 1]
print("Greed:", greed1)
print("Cookies:", cookies1)
print("Số trẻ thỏa mãn:", find_content_children(greed1, cookies1))

greed2 = [1, 2]
cookies2 = [1, 2, 3]
print("\nGreed:", greed2)
print("Cookies:", cookies2)
print("Số trẻ thỏa mãn:", find_content_children(greed2, cookies2))

greed3 = [2, 3, 4]
cookies3 = [1, 2, 3, 4]
print("\nGreed:", greed3)
print("Cookies:", cookies3)
print("Số trẻ thỏa mãn:", find_content_children(greed3, cookies3))


# =========================
# TEST ASSIGN BIKES
# =========================

print("\n=== Test Assign Bikes ===")

workers1 = [(0, 0), (2, 1)]
bikes1 = [(1, 2), (3, 3)]

assignment1, total_distance1 = assign_bikes(workers1, bikes1)
print("Workers:", workers1)
print("Bikes:", bikes1)
print("Ghép cặp:", assignment1)
print("Tổng khoảng cách:", total_distance1)

workers2 = [(0, 0), (1, 1), (2, 0)]
bikes2 = [(1, 0), (2, 2), (2, 1)]

assignment2, total_distance2 = assign_bikes(workers2, bikes2)
print("\nWorkers:", workers2)
print("Bikes:", bikes2)
print("Ghép cặp:", assignment2)
print("Tổng khoảng cách:", total_distance2)


# =========================
# PERFORMANCE ANALYSIS
# =========================

print("\n=== Benchmark Activity Selection ===")

sizes = [100, 500, 1000, 5000, 10000]
times = benchmark_activity_selection(sizes)

print("\nKết quả thời gian:", times)

print("\nPhân tích:")
print("Khi n tăng, thời gian cũng tăng theo.")
print("Do thuật toán phải sort trước nên độ phức tạp là O(n log n).")
print("Phần loop chỉ là O(n), nên chi phí chính nằm ở bước sort.")