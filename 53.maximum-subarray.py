#
# @lc app=leetcode id=53 lang=python3
#
# [53] Maximum Subarray
#

# @lc code=start
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        pass
        # when lenght is return that no only
        if len(nums)==1:
            return nums[0]

        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1 , len(nums)):
            # check whether add continus or start new subarray 
            # Decide whether to start a new subarray
            # or extend the existing subarray
            if current_sum < 0:
                current_sum = nums[i]
            else:
                current_sum += nums[i]

             # Update maximum sum
            max_sum = max(max_sum , current_sum)

        return max_sum

        
# @lc code=end

