class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        combo = []

        def dfs(i):
            if i >= len(nums):
                res.append(combo.copy())
                return
            
            print(i)
            combo.append(nums[i])
            dfs(i + 1)
            combo.pop()

            #move to end of the sequence of the curr number
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            
            dfs(i + 1) #run dfs on the next number (skipping the curr number)
        
        dfs(0)

        return res