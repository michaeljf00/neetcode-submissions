# Runtime Complexity: O(V + E)
# Space Complexity: O(V)

"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return

        nodes = {}

        def dfs(node):
            if node in nodes:
                return nodes[node]
                
            nodes[node] = Node(node.val)

            for neighbor in node.neighbors:
                nodes[node].neighbors.append(dfs(neighbor))

            return nodes[node]

        return dfs(node)