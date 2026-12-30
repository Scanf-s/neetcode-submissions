import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap: list[tuple[float, int, int]] = []
        for point in points:
            length: float = point[0] ** 2 + point[1] ** 2
            heapq.heappush_max(heap, (length, point[0], point[1]))
            if len(heap) > k:
                _ = heapq.heappop_max(heap)
        
        return [(x, y) for _, x, y in heap]
            