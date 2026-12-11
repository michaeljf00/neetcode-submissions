class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2


            if nums[mid] == target:
                return mid
            elif nums[left] < nums[right]:
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

            else: 
                if (nums[mid] < target and nums[left] > target) or (nums[mid] > target and nums[left] > target) or (nums[mid] < target and nums[left] < target):
                    left += 1
                else:
                    right = mid - 1

        return -1