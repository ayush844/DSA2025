class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        curr = []

        def helper(index):
            if len(curr) == k:
                res.append(curr[:])
                return

            if index > n:
                return

            curr.append(index)
            helper(index+1)
            curr.pop()
            helper(index+1)

        helper(1)

        return res