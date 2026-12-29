import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k: int = k
        self.arr: list[int] = nums
        heapq.heapify(self.arr)

    def add(self, val: int) -> int:
        heapq.heappush(self.arr, val)
        while len(self.arr) > self.k:
            _ = heapq.heappop(self.arr)
        return self.arr[0]
