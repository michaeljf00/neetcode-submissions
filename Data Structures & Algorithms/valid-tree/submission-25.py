# Runtime Complexity: O(V + E)
# Space Complexity: O(V + E)

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        adj_list = [[] for _ in range(n)]

        for edge in edges:
            adj_list[edge[0]].append(edge[1])
            adj_list[edge[1]].append(edge[0])

        visited = [False] * n
        def dfs(node, parent):
            if visited[node]:
                return False

            visited[node] = True

            for child in adj_list[node]:
                if child != parent and not dfs(child, node):
                    return False

            adj_list[node] = []
                
            return True

        if not dfs(0, None):
            return False
            
        for node in range(n):
            if not visited[node]:
                return False
        return True



