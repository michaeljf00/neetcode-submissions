# Runtime Complexity: O(n)
# Space Complexity: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        queue = deque([root])

        res = [[root.val]]
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                left, right = node.left, node.right
                if left:
                    level.append(left.val)
                    queue.append(left)
                if right:
                    level.append(right.val)
                    queue.append(right)
            if level:
                res.append(level)

        return res