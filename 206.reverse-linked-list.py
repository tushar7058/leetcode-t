#
# @lc app=leetcode id=206 lang=python3
#
# [206] Reverse Linked List
#

# @lc code=start
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        current = head
        while current :
            # save next node temporarly
            next_node = current.next
            # Reverse the current node's pointer
            current.next = prev
            # Move prev to the current node
            prev = current
            # Move current to the saved next node
            current = next_node
        # Return the new head
        return prev



# @lc code=end

