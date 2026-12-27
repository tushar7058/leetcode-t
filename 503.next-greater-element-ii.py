#
# @lc app=leetcode id=503 lang=python3
#
# [503] Next Greater Element II
#

# @lc code=start
class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        pass
        sstack = [] # empty stack
        result = [-1]*len(nums)
        # traverse in array twice for circular
        #  check
        for i in range(2* len(nums)):
            index = i%len(nums)
            # Find next greater element
            while sstack and nums[index] > nums[sstack[-1]]:
                poped = sstack.pop()
                result[poped] = nums[index]

            # Push indices only during first traversal
            if i <len(nums):
                sstack.append(index)

        return result


        
# @lc code=end

