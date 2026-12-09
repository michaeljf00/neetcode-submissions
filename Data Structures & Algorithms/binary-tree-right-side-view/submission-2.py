# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        self.levels = {}
        
        def dfs(node, level=0):
            if not node:
                return 

            dfs(node.right, level+1)
            dfs(node.left, level+1)

            if not level in self.levels:
                if node.right:
                    self.levels[level] = node.right.val
                elif node.left:
                    self.levels[level] = node.left.val

            return

        dfs(root)
        
        res = [root.val]
        for i in range(len(self.levels)):
            res.append(self.levels[i])
        return res


            