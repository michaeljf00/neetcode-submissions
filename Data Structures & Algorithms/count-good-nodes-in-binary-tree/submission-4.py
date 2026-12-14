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

        def check_nodes(node, greatest=-float("inf")):
            if not node:
                return 0
            
            total = 0
            if node.val >= greatest:
                total += 1
                greatest = node.val

            left = check_nodes(node.left, greatest)
            right = check_nodes(node.right, greatest)

            return left + right + total
        
        return check_nodes(root)

  