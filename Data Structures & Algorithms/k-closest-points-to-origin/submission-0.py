import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        hashmap: dict[tuple[float, int], list[int]] = {}
        heap: list[tuple[float, int]] = []
        for idx, point in enumerate(points):
            length: float = math.sqrt(point[0] ** 2 + point[1] ** 2)
            heapq.heappush_max(heap, (length, idx))
            if len(heap) > k:
                _ = heapq.heappop_max(heap)
            hashmap[(length, idx)] = point
        
        result: list[list[int]] = []
        for el in heap:
            result.append(hashmap[el])
        return result
            