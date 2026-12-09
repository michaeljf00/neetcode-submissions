# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        total = 0
        counter = head

        while counter:
            total += 1
            counter = counter.next

        dummy = ListNode(0, head)
        group_prev = dummy
        curr = head

        while total >= k:
            cut_node = curr
            prev = None

            for _ in range(k):
                next_node = curr.next
                curr.next = prev
                prev = curr
                curr = next_node

            group_prev.next = prev
            cut_node.next = curr

            group_prev = cut_node
            total -= k

        return dummy.next

