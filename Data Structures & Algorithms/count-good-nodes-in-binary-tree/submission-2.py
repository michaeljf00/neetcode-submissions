# Runtime Complexity: O(n)
# Space Complexity: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        self.total = 0

        def check_nodes(node, greatest=-float("inf")):
            if not node:
                return
            
            if node.val >= greatest:
                self.total += 1
                greatest = node.val

            left = check_nodes(node.left, greatest)
            right = check_nodes(node.right, greatest)

            return
        
        check_nodes(root)
        return self.total


            


  