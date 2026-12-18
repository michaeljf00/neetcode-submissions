# Runtime Complexity: O(n)
# Space Complexity: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        self.max_val = root.val

        def dfs(node):
            left, right = None, None

            max_val = node.val
            if node.left:
                left = dfs(node.left)
                max_val = max(max_val, node.val + left)
            if node.right:
                right = dfs(node.right)
                max_val = max(max_val, node.val + right)

            self.max_val = max(self.max_val, max_val)
            if left != None and right != None:
                self.max_val = max(self.max_val, node.val + left + right)

            return max_val

        dfs(root)
        return self.max_val

            
