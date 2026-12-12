"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

# Rnutime Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodes = {}

        curr = head
        while curr:
            nodes[curr] = Node(curr.val)
            curr = curr.next

        for curr in nodes:
            if curr.next:
                nodes[curr].next = nodes[curr.next]
            if curr.random:
                nodes[curr].random = nodes[curr.random]

        return nodes[head] if head else None