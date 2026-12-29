#
# @lc app=leetcode id=704 lang=python3
#
# [704] Binary Search
#

# @lc code=start
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        pass

        # iterate in arary
        # find mid
        # use two pointers
        # if target is less mid so right willl mid-1 else mid+1

        left = 0
        right = len(nums)-1

        while left<= right:
            # mid
            mid = (left + right )// 2

            if nums[mid] == target:
                return mid

            if nums[mid] < target:
                left = mid +1
            else:
                right = mid -1

        return -1 
                
            
# @lc code=end

