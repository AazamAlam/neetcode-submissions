class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combo = []
        res = []

        total = 0

        # numbers can be repeated so comparing i is insufficient
        def dfs(i):
            nonlocal total
            if total > target:
                return

            if i >= len(nums):
                if total == target:
                    res.append(combo.copy())
                    # total = 0 avoid zeroing out
                return
                
            combo.append(nums[i]) #add another nums[i] to the combo
            total += nums[i]
            dfs(i)

            total -= combo.pop() #backtrack and don't another copy of nums[i]
            dfs(i + 1)
        
        dfs(0)

        return res
