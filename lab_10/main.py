"""
Лабораторная работа 10. Динамическое программирование.

В файле реализованы три задачи, которые решаются методом динамического
программирования (ДП):

1. Количество уникальных путей в сетке m x n.
2. Редакционное расстояние (расстояние Левенштейна).
3. Наибольшая общая подпоследовательность (LCS).

"""


# ---------------------------------------------------------------------------
# Задача 1. Количество уникальных путей в сетке
# ---------------------------------------------------------------------------
def unique_paths(m, n):
    if m <= 0 or n <= 0:
        return 0

    dp = [[0] * n for _ in range(m)]

    for i in range(m):
        dp[i][0] = 1
    for j in range(n):
        dp[0][j] = 1

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    return dp[m - 1][n - 1]


# ---------------------------------------------------------------------------
# Задача 2. Редакционное расстояние (расстояние Левенштейна)
# ---------------------------------------------------------------------------
def edit_distance(word1, word2):
    len1, len2 = len(word1), len(word2)
    dp = [[0] * (len2 + 1) for _ in range(len1 + 1)]

    for i in range(len1 + 1):
        dp[i][0] = i
    for j in range(len2 + 1):
        dp[0][j] = j

    for i in range(1, len1 + 1):
        for j in range(1, len2 + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j - 1],  # замена
                    dp[i - 1][j],      # удаление
                    dp[i][j - 1],      # вставка
                )

    return dp[len1][len2]


# ---------------------------------------------------------------------------
# Задача 3. Наибольшая общая подпоследовательность (LCS)
# ---------------------------------------------------------------------------
def lcs_length(sequence1, sequence2):
    """Возвращает длину наибольшей общей подпоследовательности.

    ДП: dp[i][j] — длина LCS первых i символов sequence1 и первых j
    символов sequence2. Если текущие символы совпадают, они входят в
    LCS: dp[i][j] = dp[i - 1][j - 1] + 1. Иначе берётся лучший результат
    при отбрасывании одного из символов:
        dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]).
    """
    len1, len2 = len(sequence1), len(sequence2)
    dp = [[0] * (len2 + 1) for _ in range(len1 + 1)]

    for i in range(1, len1 + 1):
        for j in range(1, len2 + 1):
            if sequence1[i - 1] == sequence2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[len1][len2]


# ---------------------------------------------------------------------------
# Тестовые случаи
# ---------------------------------------------------------------------------
def run_tests():
    print("----- Задача 1: количество уникальных путей -----")
    unique_path_cases = [
        ((3, 7), 28),
        ((3, 2), 3),
        ((1, 1), 1),
        ((7, 1), 1),
        ((4, 4), 20),
        ((2, 3), 3),
    ]
    for (m, n), expected in unique_path_cases:
        result = unique_paths(m, n)
        print(f"unique_paths({m}, {n}) = {result}; ожидалось {expected}")
        assert result == expected

    print("\n----- Задача 2: редакционное расстояние -----")
    edit_distance_cases = [
        (("kitten", "sitting"), 3),
        (("flaw", "lawn"), 2),
        (("", "abc"), 3),
        (("abc", ""), 3),
        (("same", "same"), 0),
        (("intention", "execution"), 5),
    ]
    for (word1, word2), expected in edit_distance_cases:
        result = edit_distance(word1, word2)
        print(
            f"edit_distance({word1!r}, {word2!r}) = {result}; "
            f"ожидалось {expected}"
        )
        assert result == expected

    print("\n----- Задача 3: наибольшая общая подпоследовательность -----")
    lcs_cases = [
        (("ABCBDAB", "BDCABA"), 4),
        (("AGGTAB", "GXTXAYB"), 4),
        (("abc", "abc"), 3),
        (("abc", "def"), 0),
        (("", "abc"), 0),
        (("abcde", "ace"), 3),
    ]
    for (sequence1, sequence2), expected in lcs_cases:
        result = lcs_length(sequence1, sequence2)
        print(
            f"lcs_length({sequence1!r}, {sequence2!r}) = {result}; "
            f"ожидалось {expected}"
        )
        assert result == expected

    print("\nВсе тесты пройдены.")


if __name__ == "__main__":
    run_tests()
