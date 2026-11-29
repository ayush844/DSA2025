class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)
        candidates.sort()

        res = []
        curr = []

        def helper(index, remaining):
            if remaining == 0:
                res.append(curr[:])
                return

            if index >= n or remaining < 0:
                return

            for i in range(index, n):
                if i > index and candidates[i] == candidates[i-1]:
                    continue
                curr.append(candidates[i])
                helper(i+1, remaining-candidates[i])
                curr.pop()

            
        helper(0, target)

        return res