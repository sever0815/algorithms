# ----- Задача A -----
print("----- Задача A -----")

def activity_selection(activities):
    sorted_acts = sorted(activities, key=lambda x: x[1])

    selected = [sorted_acts[0]]
    last_end = sorted_acts[0][1]

    for start, end in sorted_acts[1:]:
        if start >= last_end:
            selected.append((start, end))
            last_end = end

    return selected

activities = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 8), (5, 9),
              (6, 10), (8, 11), (8, 12), (2, 13), (12, 14)]

result = activity_selection(activities)
print(result)
print("Количество:", len(result))


# ------ Задача C ---------
print("------ Задача C ---------")

import heapq

def min_cost_connect(cables):
    if len(cables) <= 1:
        return 0

    heapq.heapify(cables)
    total_cost = 0

    while len(cables) > 1:
        first  = heapq.heappop(cables)
        second = heapq.heappop(cables)
        cost = first + second
        total_cost += cost
        heapq.heappush(cables, cost)

    return total_cost

cables = [4, 3, 2, 6]
print(min_cost_connect(cables))


# ------ Задача D ---------
print("------ Задача D ---------")

def place_towers(cities, radius):
    cities = sorted(cities)
    towers = []
    i = 0
    n = len(cities)

    while i < n:
        tower_pos = cities[i] + radius
        towers.append(tower_pos)
        while i < n and cities[i] <= tower_pos + radius:
            i += 1

    return towers


cities = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
radius = 2

towers = place_towers(cities, radius)
print("Минимальное количество вышек:", len(towers))
print("Позиции вышек:", towers)
