# Runtime Complexity: O(V + E)
# Space Complexity: O(V + E)

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        adj_list = [[] for _ in range(n)]

        for start, end in edges:
            adj_list[start].append(end)
            adj_list[end].append(start)

        visited = [False] * n

        def dfs(node, parent):
            if visited[node]:
                return

            visited[node] = True
            
            for child in adj_list[node]:
                if child != parent:
                    dfs(child, node)

            return


        components = 0
        for node in range(n):
            if not visited[node]:
                dfs(node, None)
                components += 1

        return components
            