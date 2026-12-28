#
# @lc app=leetcode id=1 lang=python
#
# [1] Two Sum
#

# @lc code=start
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        # using hashammppp


        # mapp = {}
        # for i , num in enumerate(nums):
        #     complement = target-num

        #     if complement in mapp:
        #         return[mapp[complement],i]

        #     mapp[num]=i


        

        # using two for loop -> o(n*2)
        for i in range(len(nums)):
            for j in range(i+1 ,len(nums)):
                if nums[i]+ nums[j] == target:
                    return [i , j]




        




        
# @lc code=end

