# Runtime Complexity: O(n)
# Space Complexity: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        right = head
        while n > 0:
            right = right.next
            n -= 1

        dummy = ListNode(0, head)

        prev = dummy
        left = head
        while right:
            prev = left
            left, right = left.next, right.next
        prev.next = left.next
        left.next = None

        return dummy.next

        
            
        
