class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        res = []

        def helper(index):
            if index == n-1:
                res.append(nums[:])
                return

            for i in range(index, n):
                nums[i], nums[index] = nums[index], nums[i]
                helper(index+1)
                nums[i], nums[index] = nums[index], nums[i]

        helper(0)
        return res