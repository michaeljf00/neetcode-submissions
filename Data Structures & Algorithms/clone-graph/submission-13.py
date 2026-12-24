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
            if not node in nodes:
                nodes[node] = Node(node.val)

            for neighbor in node.neighbors:
                if neighbor in nodes:
                    nodes[node].neighbors.append(nodes[neighbor])
                else:
                    nodes[node].neighbors.append(dfs(neighbor))

            return nodes[node]

        return dfs(node)