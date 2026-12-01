class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        mapping = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        n = len(digits)

        res = []
        curr = []

        def helper(index):
            if index == n:
                res.append("".join(curr))
                return

            letters = mapping[digits[index]]

            for letter in letters:
                curr.append(letter)
                helper(index+1)
                curr.pop()

        helper(0)

        return res