import heapq


def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    if k <= 0:
        return []
    heap: list[tuple[int, int, int]] = []
    for x, y in points:
        dist = -(x * x + y * y)
        if len(heap) < k:
            heapq.heappush(heap, (dist, x, y))
        elif dist > heap[0][0]:
            heapq.heapreplace(heap, (dist, x, y))
    return [[x, y] for _, x, y in heap]


def k_closest_sorted(points: list[list[int]], k: int) -> list[list[int]]:
    return sorted(k_closest(points, k))
