# Runtime Complexity: O(n)
# Space Complexity: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        remainder = 0
        curr1, curr2 = l1, l2
        dummy = ListNode(-1)
        res = dummy

        while curr1 or curr2:
            c1, c2 = 0, 0
            if curr1:
                c1 = curr1.val
            if curr2:
                c2 = curr2.val
            total = c1 + c2 + carry
            carry = total // 10
            remainder = total % 10
            res.next = ListNode(remainder)
            res = res.next
            if curr1:
                curr1 = curr1.next
            if curr2:
                curr2 = curr2.next

        if carry > 0:
            res.next = ListNode(carry)

        return dummy.next
