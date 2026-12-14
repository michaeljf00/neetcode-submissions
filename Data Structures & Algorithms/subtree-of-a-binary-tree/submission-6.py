# Runtime Compleixty: O(m * n)
# Space Complexity: O(m * n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def compare(root, subRoot):
            if not root and not subRoot:
                return True

            if not root or not subRoot or (root.val != subRoot.val):
                return False

            left = compare(root.left, subRoot.left)
            right = compare(root.right, subRoot.right)
        
            return left and right

        def check_nodes(node, subRoot):
            if not node:
                return False

            if compare(node, subRoot):
                return True

            return check_nodes(node.left, subRoot) or check_nodes(node.right, subRoot)       

        return check_nodes(root, subRoot)   
