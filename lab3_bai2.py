# lab3_bai2.py
# Bài 2 - N-Queens với pruning

import time


def is_safe(board, row, col, n):
    """
    Kiểm tra đặt quân hậu ở vị trí (row, col) có hợp lệ không.
    board[i] = j nghĩa là quân hậu ở hàng i, cột j.
    """

    for prev_row in range(row):
        prev_col = board[prev_row]

        # Kiểm tra cùng cột
        if prev_col == col:
            return False

        # Kiểm tra cùng đường chéo
        if abs(prev_row - row) == abs(prev_col - col):
            return False

    return True


def print_board(solution, n):
    """
    In bàn cờ N x N với quân hậu
    """
    for row in range(n):
        line = ""
        for col in range(n):
            if solution[row] == col:
                line += "Q "
            else:
                line += ". "
        print(line)
    print()


class Counter:
    """
    Class dùng để đếm số lần gọi hàm và số lời giải
    """

    def __init__(self):
        self.total_calls = 0
        self.solutions = 0

    def report(self):
        print(f"Tổng số lần gọi: {self.total_calls}")
        print(f"Số giải pháp tìm được: {self.solutions}")


def is_valid_board(board, n):
    """
    Kiểm tra toàn bộ bàn cờ có hợp lệ không.
    Dùng cho phiên bản không pruning.
    """

    for row1 in range(n):
        for row2 in range(row1 + 1, n):
            col1 = board[row1]
            col2 = board[row2]

            # Cùng cột
            if col1 == col2:
                return False

            # Cùng đường chéo
            if abs(row1 - row2) == abs(col1 - col2):
                return False

    return True


def solve_n_queens_no_pruning(n):
    """
    N-Queens KHÔNG có pruning.
    Không kiểm tra hợp lệ trước khi đệ quy.
    Chỉ kiểm tra khi đã đặt đủ n quân hậu.
    """

    counter = Counter()
    result = []
    board = []

    def backtrack(row):
        counter.total_calls += 1

        # Base case: đã đặt đủ n quân hậu
        if row == n:
            if is_valid_board(board, n):
                result.append(board.copy())
                counter.solutions += 1
            return

        # Recursive case: thử tất cả các cột, không kiểm tra trước
        for col in range(n):
            # CHOOSE
            board.append(col)

            # EXPLORE
            backtrack(row + 1)

            # UNCHOOSE
            board.pop()

    backtrack(0)
    counter.report()
    return result


def solve_n_queens_with_pruning(n):
    """
    N-Queens CÓ pruning.
    Kiểm tra is_safe trước khi đệ quy để cắt nhánh sai sớm.
    """

    counter = Counter()
    result = []
    board = []

    def backtrack(row):
        counter.total_calls += 1

        # Base case: đã đặt đủ n quân hậu
        if row == n:
            result.append(board.copy())
            counter.solutions += 1
            return

        # Recursive case: thử từng cột
        for col in range(n):
            # PRUNING: chỉ đi tiếp nếu vị trí này hợp lệ
            if is_safe(board, row, col, n):
                # CHOOSE
                board.append(col)

                # EXPLORE
                backtrack(row + 1)

                # UNCHOOSE
                board.pop()

    backtrack(0)
    counter.report()
    return result


def compare_n_queens(n):
    """
    So sánh N-Queens không pruning và có pruning
    """

    print(f"\n{'=' * 50}")
    print(f"So sánh N-Queens với N = {n}")
    print(f"{'=' * 50}")

    print("\n[1] KHÔNG có pruning:")
    start = time.time()
    result1 = solve_n_queens_no_pruning(n)
    time1 = time.time() - start
    print(f"Thời gian: {time1:.6f}s")

    print("\n[2] CÓ pruning:")
    start = time.time()
    result2 = solve_n_queens_with_pruning(n)
    time2 = time.time() - start
    print(f"Thời gian: {time2:.6f}s")

    if time2 > 0:
        print(f"\nTốc độ tăng: {time1 / time2:.2f}x")

    if len(result2) > 0:
        print(f"\nMột giải pháp mẫu cho {n}-Queens:")
        print_board(result2[0], n)


# Test
compare_n_queens(4)
compare_n_queens(5)
compare_n_queens(6)