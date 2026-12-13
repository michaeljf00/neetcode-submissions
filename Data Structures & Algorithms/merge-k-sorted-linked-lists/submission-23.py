# Runtime Complexity: O(k + n log k)
# Space Complexity: O(log k)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        if len(lists) == 1:
            return lists[0]

        
        def divide(lists, left, right):
            if left > right:
                return None
            if left == right:
                return lists[left]

            mid = (left + right) // 2
        
            left_head = divide(lists, left, mid)
            right_head = divide(lists, mid + 1, right)

            return sort(left_head, right_head)

        def sort(node1, node2):

            curr1, curr2 = node1, node2
            prev = dummy = ListNode()
            while curr1 and curr2:
                if curr1.val < curr2.val:
                    prev.next = curr1
                    curr1 = curr1.next
                else:
                    prev.next = curr2
                    curr2 = curr2.next
                prev = prev.next

            if curr1:
                prev.next = curr1
            elif curr2:
                prev.next = curr2

            return dummy.next

        return divide(lists, 0, len(lists)-1)

