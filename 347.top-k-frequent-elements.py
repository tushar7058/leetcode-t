#
# @lc app=leetcode id=347 lang=python3
#
# [347] Top K Frequent Elements
#

# @lc code=start
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # hashmapp
        # store the element as per the count
        # return top k elements from the map 
        # return that element in list
      
        hashmapp = {}

        for num in nums:
            hashmapp[num] = 1 + hashmapp.get(num,0)

        # create a bucket  where index = frequency
        # size  is len(nums)+ 1 because maz frequency is len(nums)
        freq = [[]for _ in range(len(nums)+1)]
        for num , c in hashmapp.items():
            freq[c].append(num)

        # iterate backwards from highest frequency  to collect top k
        res = []
        for i in range(len(freq)-1 , 0 , -1):
            for num in freq[i]:
                res.append(num)

                if len(res) == k:
                    return res

              
# @lc code=end

