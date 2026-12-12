# Runtime Complexity: O(n)
# Space Complexity: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        counter = head
        length = 0
        while counter:
            counter = counter.next
            length += 1

        prev = None
        curr = head
        for _ in range(math.ceil(length / 2)):
            prev = curr
            curr = curr.next
        prev.next = None

        prev = None
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        curr = prev
        curr2 = head
        while curr:
            next_curr2 = curr2.next
            curr2.next = curr
            curr2 = next_curr2
            next_curr = curr.next
            curr.next = curr2
            curr = next_curr



