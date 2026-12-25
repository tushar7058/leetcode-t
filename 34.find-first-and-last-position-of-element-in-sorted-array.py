#
# @lc app=leetcode id=34 lang=python3
#
# [34] Find First and Last Position of Element in Sorted Array
#

# @lc code=start
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        first = -1
        last = -1

        left = 0
        right = len(nums)-1

        # first binary search to  find starting position
        while left<=right:
            mid = (left+right)//2

            if nums[mid] == target:
                first = mid
                right = mid-1

            elif nums[mid]<target:
                left = mid+1

            else:
                right = mid-1

        # reset both pointers
        left = 0
        right = len(nums)-1

        # second binary search : find ending position
        while left<=right:
            mid = (left+right)//2
            if nums[mid] == target:
                last = mid
                left =mid+1
            elif nums[mid]<target:
                left = mid+1
            else:
                right = mid-1
        return [first,last]

            
        
# @lc code=end

