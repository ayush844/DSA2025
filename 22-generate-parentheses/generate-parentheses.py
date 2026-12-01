class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        curr = []
        def helper(open_count, close_count):
            if close_count == n:
                res.append("".join(curr))
                return

            if open_count < n:
                curr.append("(")
                helper(open_count+1, close_count)
                curr.pop()

            if close_count < open_count:
                curr.append(")")
                helper(open_count, close_count+1)
                curr.pop()

        helper(0, 0)

        return res