# Runtime Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        max_area = 0

        stack = [] # store tuple (index, height)
        
        for right, r_height in enumerate(heights):
            start = right
            while stack and r_height < stack[-1][1]:
                left, l_height = stack.pop()
                max_area = max(max_area, l_height * (right - left))
                start = left
            stack.append((start, heights[right]))

        for left, height in stack:
            max_area = max(max_area, height * (len(heights) - left))


        return max_area