# Runtime Complexity: O(m * n)
# Space Complexity: O(m * n)

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        visited_pacific = set()
        visited_atlantic = set()
        
        def dfs(i, j, prev_height, is_pacific):
            if i < 0 or i == len(heights) or j < 0 or j == len(heights[0]) or heights[i][j] < prev_height or heights[i][j] == -1:
                return

            if is_pacific:
                if (i, j) in visited_pacific:
                    return
                else:
                    visited_pacific.add((i, j))
            else:
                if (i, j) in visited_atlantic:
                    return
                else:
                    visited_atlantic.add((i, j))

            height = heights[i][j]

            dfs(i-1, j, height, is_pacific)
            dfs(i+1, j, height, is_pacific)
            dfs(i, j-1, height, is_pacific)
            dfs(i, j+1, height, is_pacific)

            return

        for i in range(len(heights)):
            dfs(i, 0, -1, True)
            dfs(i, len(heights[0])-1, -1, False)

        for j in range(len(heights[0])):
            dfs(0, j, -1, True)
            dfs(len(heights)-1, j, -1, False)

        res = []
        for coord in visited_pacific & visited_atlantic:
            res.append([coord[0], coord[1]])

        return res


