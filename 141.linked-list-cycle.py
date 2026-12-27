#
# @lc app=leetcode id=141 lang=python3
#
# [141] Linked List Cycle
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        # check whether fast and its next node exist
        while fast and fast.next:
            # move slow with one step
            slow = slow.next

            # move fast with two points
            fast = fast.next.next


            # check whether two ponter meet at one point or not
            if slow is fast:
                return True
        # not meet 
        return False
        
# @lc code=end

