# Runtime Complexity: O(n)
# Space Complexity: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def get_kth(node, k):
            while node and k > 0:
                node = node.next
                k -= 1
            return node 


        dummy = ListNode(0, head)

        group_prev = dummy # start count of k and dummy node

        while True:
            kth = get_kth(group_prev, k)
            if not kth:
                break
            group_next = kth.next

            prev, curr = kth.next, group_prev.next
            while curr != group_next:
                next_node = curr.next
                curr.next = prev
                prev = curr
                curr = next_node

            end_node = group_prev.next
            group_prev.next = kth
            group_prev = end_node

        return dummy.next
