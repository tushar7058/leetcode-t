#
# @lc app=leetcode id=3 lang=python3
#
# [3] Longest Substring Without Repeating Characters
#

# @lc code=start
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        pass
        left = 0
        seen = set()
        max_length = 0
        for right in range(len(s)):
            # Shrink the window if a duplicate exists
            while s[right] in seen :
                seen.remove(s[left])
                left+=1

              # Add the current character
            seen.add(s[right])
              # Calculate current window length
            window_length = right -left+1
             # Update maximum length
            max_length = max(max_length ,window_length)

        return max_length


# @lc code=end

