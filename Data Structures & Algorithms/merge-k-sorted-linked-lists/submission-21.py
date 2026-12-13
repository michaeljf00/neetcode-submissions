# Runtime Complexity: O(k + n log k)
# Space Complexity: O(k)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        mergedLists = dummy = ListNode()

        curr1 = lists[0]

        def sort(left, right):
            prev = dummy = ListNode()

            curr1, curr2 = left, right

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

        def divide(lists, left, right):
            if left > right:
                return None
            if left == right:
                return lists[left]

            mid = (left + right) // 2
            left_node = divide(lists, left, mid)
            right_node = divide(lists, mid + 1, right)

            return sort(left_node, right_node)

        return divide(lists, 0, len(lists)-1)





            





            
            