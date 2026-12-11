# Runtime Complexity: O(log n)
# Space Complexity: O(1)

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] >= nums[left]:
                if nums[mid] < target or target < nums[left]:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                4, 5, 1, 2, 3
                if nums[mid] < target and target < nums[left]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1