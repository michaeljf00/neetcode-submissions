# Runtime Complexity: O(2^(t/m))
# Space Complexity: O(t/m)

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []
        
        def dfs(i, perm, total):
            if i == len(nums) or total > target:
                return

            if total == target:
                res.append(perm.copy())
                return

            perm.append(nums[i])
            dfs(i, perm, total+nums[i])
            perm.pop()
            dfs(i+1, perm, total)

        dfs(0, [], 0)
        return res
