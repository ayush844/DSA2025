class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> list[int]:

        results = []

        def helper(num, digitLeft):
            if digitLeft == 0:
                results.append(num)
                return

            last = num%10

            if last+k <= 9:
                helper(num*10 + last+k, digitLeft-1)
            
            if last - k >= 0 and k != 0:
                helper(num*10 + last-k, digitLeft-1)

        for firstNum in range(1, 10):
            helper(firstNum, n-1)

        return results