#
# @lc app=leetcode id=84 lang=python3
#
# [84] Largest Rectangle in Histogram
#

# @lc code=start
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        pass

        sstack = []
        max_area = 0

        for i in range(len(heights)+1):
            current_height = heights[i] if i<len(heights) else 0

            while sstack and current_height < heights[sstack[-1]]:
                poped = sstack.pop()
                height = heights[poped]

                right = i
                left = sstack[-1] if sstack else -1

                width = right-left-1

                area = height * width

                max_area = max(max_area ,area)

            if i <len(heights):
                sstack.append(i)
        return max_area


# @lc code=end

