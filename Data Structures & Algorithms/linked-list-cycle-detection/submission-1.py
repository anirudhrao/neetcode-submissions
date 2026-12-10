# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        slowPtr = head
        fastPtr = head.next
        while slowPtr and fastPtr:
            if slowPtr == fastPtr: # Found a cycle
                return True
            slowPtr = slowPtr.next
            fastPtr = fastPtr.next
            if fastPtr:
                fastPtr = fastPtr.next
        return False