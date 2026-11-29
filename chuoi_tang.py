def longest_growth_streak(revenues):
    if not revenues:
        return 0, None, 0

    current_length = best_length = 1
    current_start = best_start = 1
    comparisons = 0

    # Mỗi cặp ngày liền nhau chỉ được so sánh một lần: O(n).
    for i in range(1, len(revenues)):
        comparisons += 1
        if revenues[i] > revenues[i - 1]:
            current_length += 1
        else:
            current_length = 1
            current_start = i + 1

        # Chỉ cập nhật khi dài hơn để giữ chuỗi sớm nhất nếu bằng nhau.
        if current_length > best_length:
            best_length = current_length
            best_start = current_start

    return best_length, best_start, comparisons


def streak_message(revenues):
    length, start, _ = longest_growth_streak(revenues)
    if length == 0:
        return "Chưa có dữ liệu doanh thu."
    if length == 1:
        return "Chưa có hai ngày liên tiếp nào doanh thu tăng."
    end = start + length - 1
    return f"Chuỗi tăng dài nhất: {length} ngày, từ ngày {start} đến ngày {end}."


if __name__ == "__main__":
    revenues = [12, 15, 15, 18, 21, 25, 20, 22, 30]
    print("Tháng 11:", longest_growth_streak(revenues))
    print(streak_message(revenues))
    print(streak_message([5, 7, 9, 3, 4, 6]))
    print(streak_message([9, 8, 6, 6, 2]))
    print(streak_message([4, 6, 2, 3, 5, 8]))
    print(streak_message([10]))
    print(streak_message([]))
    print(f"1.000 ngày: {longest_growth_streak(list(range(1000)))[2]} lần so sánh")
