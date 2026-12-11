# Runtime Complexity: O(log n)
# Space Complexity: O(1)

class Solution:
    def findMin(self, nums: List[int]) -> int:

        min_val = nums[0]
         
        left = 0
        right = len(nums)-1

        while left <= right:

            if nums[left] < nums[right]:
                return min(min_val, nums[left])

            mid = (left + right) // 2

            min_val = min(min_val, nums[mid])

            if nums[mid] >= nums[left]:
                left = mid + 1
            else:
                right = mid - 1
        
        return min_val