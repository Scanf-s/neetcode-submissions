class Solution:

    def recursion(
        self,
        candidates: list[int],
        idx: int,
        cur_nums: list[int],
        target: int,
        result: list[list[int]]
    ) -> None:
        cur_sum: int = sum(cur_nums)
        if cur_sum > target:
            return
        elif cur_sum == target:
            result.append(cur_nums.copy())
            return
        else:
            for i in range(idx, len(candidates)):
                cur_nums.append(candidates[i])
                self.recursion(candidates, i, cur_nums, target, result)
                cur_nums.pop()

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result: list[list[int]] = []
        self.recursion(candidates, 0, [], target, result)
        return result
