# Runtime Complexity: O(n)
# Space Complexity: O(h)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Follow inorder traversal

        self.kth_smallest = 0
        self.count = 0

        def dfs(node):
            if not node:
                return
            dfs(node.left)
            self.count += 1
            if self.count == k:
                self.kth_smallest = node.val
            dfs(node.right)
            return
            
        dfs(root)
        return self.kth_smallest