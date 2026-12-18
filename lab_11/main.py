# Двоичная куча
class BinaryHeap:

    def __init__(self, items=None):
        self.data = list(items) if items else []
        self._heapify()

    def __len__(self):
        return len(self.data)

    def __bool__(self):
        return bool(self.data)

    def _heapify(self):
        for i in range(len(self.data) // 2 - 1, -1, -1):
            self._sift_down(i)

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.data[parent] <= self.data[i]:
                break
            self.data[parent], self.data[i] = self.data[i], self.data[parent]
            i = parent

    def _sift_down(self, i):
        n = len(self.data)
        while True:
            left, right = 2 * i + 1, 2 * i + 2
            smallest = i
            if left < n and self.data[left] < self.data[smallest]:
                smallest = left
            if right < n and self.data[right] < self.data[smallest]:
                smallest = right
            if smallest == i:
                break
            self.data[i], self.data[smallest] = self.data[smallest], self.data[i]
            i = smallest

    def insert(self, value):
        self.data.append(value)
        self._sift_up(len(self.data) - 1)

    def find_min(self):
        if not self.data:
            raise IndexError("куча пуста")
        return self.data[0]

    def delete_min(self):
        if not self.data:
            raise IndexError("куча пуста")
        minimum = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            self._sift_down(0)
        return minimum

    def merge(self, other):
        self.data.extend(other.data)
        other.data.clear()
        self._heapify()
        return self


class _Node:
    __slots__ = ("value", "left", "right", "dist")

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.dist = 1


def _dist(node):
    return node.dist if node else 0


def _merge_nodes(a, b):
    if a is None:
        return b
    if b is None:
        return a
    if a.value > b.value:
        a, b = b, a

    a.right = _merge_nodes(a.right, b)

    if _dist(a.left) < _dist(a.right):
        a.left, a.right = a.right, a.left
    a.dist = _dist(a.right) + 1
    return a

# Левосторонняя куча
class LeftistHeap:

    def __init__(self, items=None):
        self.root = None
        self.size = 0
        for item in (items or []):
            self.insert(item)

    def __len__(self):
        return self.size

    def __bool__(self):
        return self.root is not None

    def insert(self, value):
        self.root = _merge_nodes(self.root, _Node(value))
        self.size += 1

    def find_min(self):
        if self.root is None:
            raise IndexError("куча пуста")
        return self.root.value

    def delete_min(self):
        if self.root is None:
            raise IndexError("куча пуста")
        minimum = self.root.value
        self.root = _merge_nodes(self.root.left, self.root.right)
        self.size -= 1
        return minimum

    def merge(self, other):
        self.root = _merge_nodes(self.root, other.root)
        self.size += other.size
        other.root = None
        other.size = 0
        return self


def drain(heap):
    result = []
    while heap:
        result.append(heap.delete_min())
    return result


def demo(name, heap_cls):
    print(f"----- {name} -----")
    heap = heap_cls([5, 3, 8, 1, 9, 2])
    heap.insert(0)
    heap.insert(7)
    print("Минимум:", heap.find_min())
    print("Удалили:", heap.delete_min(), heap.delete_min())

    h2 = heap_cls([4, 6, 10])
    h3 = heap_cls([11, 12])
    heap.merge(h2).merge(h3)
    print("h2 пуста после merge:", len(h2) == 0)

    result = drain(heap)
    print("Все элементы по возрастанию:", result)
    assert result == sorted(result)

    try:
        heap_cls().find_min()
        raise AssertionError("Ожидалось исключение")
    except IndexError:
        print("Пустая куча: исключение есть\n")


if __name__ == "__main__":
    demo("Двоичная куча", BinaryHeap)
    demo("Левосторонняя куча", LeftistHeap)
    print("Все тесты пройдены.")
