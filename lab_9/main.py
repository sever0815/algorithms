import heapq

# ----- Задача A: выбор максимального числа активностей -----
def activity_selection(activities):
    if not activities:
        return []

    sorted_activities = sorted(activities, key=lambda activity: activity[1])
    selected = [sorted_activities[0]]
    last_end = sorted_activities[0][1]

    for start, end in sorted_activities[1:]:
        if start >= last_end:
            selected.append((start, end))
            last_end = end

    return selected


# ----- Задача C: минимальная стоимость соединения кабелей -----
def min_cost_connect(cables):
    if len(cables) <= 1:
        return 0

    heap = list(cables)
    heapq.heapify(heap)
    total_cost = 0

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        cost = first + second
        total_cost += cost
        heapq.heappush(heap, cost)

    return total_cost


# ----- Задача D: минимальное количество вышек связи -----
def place_towers(cities, radius):
    cities = sorted(cities)
    towers = []
    i = 0

    while i < len(cities):
        tower_position = cities[i] + radius
        towers.append(tower_position)

        coverage_right = tower_position + radius
        while i < len(cities) and cities[i] <= coverage_right:
            i += 1

    return towers


if __name__ == "__main__":
    print("----- Задача A -----")
    activities = [
        (1, 4), (3, 5), (0, 6), (5, 7), (3, 8), (5, 9),
        (6, 10), (8, 11), (8, 12), (2, 13), (12, 14),
    ]
    selected_activities = activity_selection(activities)
    print("Выбранные активности:", selected_activities)
    print("Количество:", len(selected_activities))

    print("\n----- Задача C -----")
    cables = [4, 3, 2, 6]
    print("Кабели:", cables)
    print("Минимальная стоимость соединений:", min_cost_connect(cables))

    print("\n----- Задача D -----")
    cities = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    radius = 2
    towers = place_towers(cities, radius)
    print("Минимальное количество вышек:", len(towers))
    print("Позиции вышек:", towers)
