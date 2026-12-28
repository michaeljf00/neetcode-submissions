# Runtime Complexity: O(V + E)
# Space complexity: O(V + E)

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        nodes = [[] for _ in range(numCourses)]
        
        for course, pre in prerequisites:
            nodes[course].append(pre)

        def dfs(node, visited):
            if visited[node]:
                return False

            visited[node] = True

            for child in nodes[node]:
                if not dfs(child, visited):
                    return False

            visited[node] = False
            nodes[node] = []

            return True

        visited = [False] * numCourses
        for node in range(len(nodes)):
            if not visited[node]:
                if not dfs(node, [False] * numCourses):
                    return False
                visited[node] = True

        return True

        