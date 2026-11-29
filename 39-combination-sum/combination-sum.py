class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)

        res = []
        curr = []

        def helper(index, remaining):
            if index >= n or remaining < 0:
                return

            if remaining == 0:
                res.append(curr[:])
                return

            for j in range(index, n):
                curr.append(candidates[j])
                helper(j, remaining - candidates[j])
                curr.pop()

        helper(0, target)

        return res