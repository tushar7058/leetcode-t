#
# @lc app=leetcode id=20 lang=python
#
# [20] Valid Parentheses
#

# @lc code=start
class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """

        sstack = []

        hashmapp = {
            ")":"(",
            "]":"[",
            "}":"{"
        }

        for i in range(len(s)):
            if s[i] == "(" or s[i]=="[" or s[i]=="{":
                sstack.append(s[i])

            else:
                # check whether stack is empty
                if not sstack:
                    return False
                # Check whether brackets match
                if sstack[-1]!= hashmapp[s[i]]:
                    return False

                 # If brackets match, pop the opening bracket
                sstack.pop()

         # Check whether all brackets are matched
        return not sstack
            

    
# @lc code=end

