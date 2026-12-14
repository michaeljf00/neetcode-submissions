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
        self.levels = {}

        def dfs(node, level):
            if not node:
                return

            if not level in self.levels:
                self.levels[level] = node.val

            right = dfs(node.right, level + 1)
            left = dfs(node.left, level + 1)

            return

        dfs(root, 0)

        res = []

        for i in range(len(self.levels)):
            res.append(self.levels[i])
        
        return res


