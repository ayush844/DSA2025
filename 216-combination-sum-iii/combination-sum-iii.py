class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []
        curr = []

        def helper(i, remaining):
            if len(curr) == k and remaining == 0:
                res.append(curr[:])
                return

            if remaining < 0 or i > 9:
                return

            for j in range(i, 10):
                curr.append(j)
                helper(j+1, remaining - j)
                curr.pop()


        helper(1, n)
        return res