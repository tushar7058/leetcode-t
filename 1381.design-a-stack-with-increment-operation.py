#
# @lc app=leetcode id=1381 lang=python3
#
# [1381] Design a Stack With Increment Operation
#

# @lc code=start
class CustomStack:
    def __init__(self, maxSize: int):
        self.stack = []
        self.maxSize= maxSize
    def push(self, x: int) -> None:
        if len(self.stack)<self.maxSize:
            self.stack.append(x)
            
    # def pop(self) -> int:
    #     if not self.stack:
    #         return -1      
    #     else:
    #         return self.stack.pop()
    
    def pop(self) -> int:
        if not self.stack:
            return -1

        element = self.stack[-1]
        del self.stack[-1]
        return element

    def increment(self, k: int, val: int) -> None:
        limit = min(k , len(self.stack))
        i = 0

        while i <limit:
            self.stack[i]+=val 
            i+=1





# Your CustomStack object will be instantiated and called as such:
# obj = CustomStack(maxSize)
# obj.push(x)
# param_2 = obj.pop()
# obj.increment(k,val)
# @lc code=end

