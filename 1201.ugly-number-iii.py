#
# @lc app=leetcode id=1201 lang=python
#
# [1201] Ugly Number III
#

# @lc code=start
class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        # brute force thinking
        # i = 1
        # count = 0
        # while True:
        #     if i % a == 0 or i % b == 0 or i % c == 0:
        #         count+=1

        #     if count ==n:
        #         return i
        #     i+=1

        # optimzation with lcm and binary search
        import math  


        def lcm(x, y):
            return (x * y) // math.gcd(x, y)

        ab = lcm(a,b)
        bc = lcm(b,c)
        ac = lcm(a,c)
        abc= lcm(ab,c)

        def count(x):
            return  x//a + x//b + x//c- x//ab -x//bc- x//ac+ x//abc

        left = 1
        right = 2*10**9

        # binary search
        while left<right:
            # mid
            mid = (left+right)//2

            # mid is 
            if count(mid)<n:
                left = mid+1
            else:
                right=mid

        return left
                




# @lc code=end

