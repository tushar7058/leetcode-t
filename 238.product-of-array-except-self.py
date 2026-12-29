#
# @lc app=leetcode id=238 lang=python3
#
# [238] Product of Array Except Self
#

# @lc code=start
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result= [1]*n

        # prefi pass
        prefix = 1
        for  i in range(n):
            result[i] = prefix
            prefix *= nums[i]

        # suffix pass
        suffix = 1
        for i in range(n-1, -1 , -1):
            result[i] *= suffix
            suffix *= nums[i]
            
        return result
            # @lc code=end

