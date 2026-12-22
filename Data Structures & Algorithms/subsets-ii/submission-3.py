class Solution:
    def recursion(self, nums: list[int], result: list[list[int]], cur: list[int], idx: int) -> None:
        if not nums or idx >= len(nums):
            return

        for i in range(idx, len(nums)):
            if i > idx and nums[i] == nums[i - 1]:
                continue
            cur.append(nums[i])
            result.append(cur.copy())
            self.recursion(nums, result, cur, i + 1)
            cur.pop()

    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]
        
        sorted_nums: list[int] = sorted(nums)
        result: list[list[int]] = [[]]
        self.recursion(sorted_nums, result, [], 0)

        return result
