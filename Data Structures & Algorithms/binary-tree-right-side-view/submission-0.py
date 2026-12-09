# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        self.levels = {}
        
        def dfs(node, level=0):
            if not node:
                return 

            dfs(node.left, level+1)
            dfs(node.right, level+1)

            if not level in self.levels:
                self.levels[level] = []
            self.levels[level].append(node.val)
            return

        dfs(root)
        
        res = []
        for i in range(len(self.levels)):
            res.append(self.levels[i][-1])
        return res


            