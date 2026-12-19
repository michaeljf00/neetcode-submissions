# Runtime Complexity: O(n)
# Space Complexity: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:  
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        serialized = []

        def dfs(node):
            if not node:
                serialized.append('#')
                return

            serialized.append(str(node.val))

            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ','.join(serialized)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        data_list = data.split(',')

        self.i = 0

        def dfs(data_list):
            if data_list[self.i] == '#':
                self.i += 1
                return None

            node = TreeNode(int(data_list[self.i]))
            self.i += 1

            node.left = dfs(data_list)
            node.right = dfs(data_list)

            return node

        return dfs(data_list)



            





