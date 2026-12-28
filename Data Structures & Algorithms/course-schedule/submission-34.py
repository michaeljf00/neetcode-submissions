# Runtime Complexity: O(V + E)
# Space complexity: O(V + E)

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        nodes = [[] for _ in range(numCourses)]
        
        for course, pre in prerequisites:
            nodes[course].append(pre)

        visited = [False] * numCourses
        
        def dfs(node):
            if visited[node]:
                return False

            visited[node] = True

            for child in nodes[node]:
                if not dfs(child):
                    return False

            visited[node] = False
            nodes[node] = []
          
            return True

        for node in range(numCourses):
            if not dfs(node):
                return False

        return True

        