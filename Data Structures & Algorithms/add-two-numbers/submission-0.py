# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = l1
        curr2 = l2

        val1 = 0
        tens1 = 1
        while curr1:
            val1 += int(curr1.val) * tens1
            curr1 = curr1.next
            tens1 *= 10

        val2 = 0
        tens2 = 1
        while curr2:
            val2 += int(curr2.val) * tens2
            curr2 = curr2.next
            tens2 *= 10

        dummy = ListNode()
        curr = dummy
        for c in str(val1 + val2)[::-1]:
            node = ListNode(c)
            curr.next = node
            curr = node

        return dummy.next


