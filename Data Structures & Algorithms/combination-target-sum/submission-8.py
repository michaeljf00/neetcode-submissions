class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []
        
        def dfs(i, perm, total):
            if i == len(nums) or total > target:
                return

            if total == target:
                res.append(perm)
                return

            dfs(i, perm+[nums[i]], total+nums[i])
            dfs(i+1, perm, total)

        dfs(0, [], 0)
        return res
