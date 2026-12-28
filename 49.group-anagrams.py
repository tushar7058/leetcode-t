#
# @lc app=leetcode id=49 lang=python3
#
# [49] Group Anagrams
#

# @lc code=start
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        groups = {}

        for word in strs:
            # sort the letter of the word to make a common key
            # example :-> "eat" ['a','e','t'] -> 'aet
            key = "".join(sorted(word))

            # if we havents seen this key yet , create new empty list for it
            if key not in groups:
                groups[key] = []


            # add the original word to its matching group
            groups[key].append(word)

            # return the grouped list
        return list(groups.values())
# @lc code=end

