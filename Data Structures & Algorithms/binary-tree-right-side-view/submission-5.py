# Runtime Complexity: O(n)
# Space Complexity: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []

        def dfs(node, level):
            if not node:
                return

            if level == len(res):
                res.append(node.val)

            right = dfs(node.right, level + 1)
            left = dfs(node.left, level + 1)

            return

        dfs(root, 0)
        
        return res


