#
# @lc app=leetcode id=32 lang=python3
#
# [32] Longest Valid Parentheses
#

# @lc code=start
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # for empty string
        if s == "":
            return 0

        # stack + index tracking
        sstack = [-1]
        maxlength = 0

        for index , char in enumerate(s):
            if char== "(":
                sstack.append(index)

            else:
                sstack.pop()

                if not sstack:
                    sstack.append(index)
                else:
                    lenght =index-sstack[-1]
                    maxlength = max(maxlength,lenght)

        return maxlength







        
# @lc code=end

