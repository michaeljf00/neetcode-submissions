# Runtime Complexity: O(n)
# Space Complexity: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        self.is_balanced = True
        
        def dfs(node):
            if not node:
                return 0

            left, right = dfs(node.left), dfs(node.right)

            if abs(left - right) > 1:
                self.is_balanced = False
                return 0

            return max(left, right) + 1

        dfs(root)
        dfs(root.left)
        dfs(root.right)
        return self.is_balanced



   